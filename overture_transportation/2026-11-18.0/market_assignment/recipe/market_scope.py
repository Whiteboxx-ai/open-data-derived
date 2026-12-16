"""Geographic scope projection for retained Overture Transportation rows."""

from __future__ import annotations

import re
from collections.abc import Sequence
from dataclasses import dataclass

BUCKETS = 1024

_TABLE = re.compile(r"[a-z][a-z0-9-]*\.[A-Za-z_][A-Za-z_0-9]*\.[A-Za-z_][A-Za-z_0-9]*")


def _table(name: str) -> str:
    if not _TABLE.fullmatch(name):
        raise ValueError("a fully qualified BigQuery table is required")
    return f"`{name}`"


@dataclass(frozen=True)
class ValidatedRepair:
    """Bind an independently checked repair to its original and repaired geometry."""

    id: str
    country: str
    original_sha256: str
    repaired_sha256: str

    def __post_init__(self) -> None:
        if (
            not _uuid(self.id)
            or not re.fullmatch(r"[A-Z]{2}", self.country)
            or not re.fullmatch(r"[0-9a-f]{64}", self.original_sha256)
            or not re.fullmatch(r"[0-9a-f]{64}", self.repaired_sha256)
        ):
            raise ValueError("a repair requires a feature UUID, country, and two WKB digests")


@dataclass(frozen=True)
class ExactSubdivision:
    """A checked planar subdivision bound to its input and ordered output digests."""

    id: str
    country: str
    original_sha256: str
    count: int
    ordered_components_sha256: str

    def __post_init__(self) -> None:
        if (
            not _uuid(self.id)
            or not re.fullmatch(r"[A-Z]{2}", self.country)
            or not re.fullmatch(r"[0-9a-f]{64}", self.original_sha256)
            or type(self.count) is not int
            or self.count < 2
            or not re.fullmatch(r"[0-9a-f]{64}", self.ordered_components_sha256)
        ):
            raise ValueError("an exact subdivision requires a UUID, country, source and component digests, and count")


def _uuid(value: str) -> bool:
    return re.fullmatch(r"[0-9a-f]{8}(?:-[0-9a-f]{4}){3}-[0-9a-f]{12}", value) is not None


def area_reference_sql(
    areas: str,
    repairs: Sequence[ValidatedRepair],
    *,
    subdivision: ExactSubdivision | None = None,
    components_table: str | None = None,
) -> str:
    """Prepare valid regions once without silently discarding invalid geometry."""
    if len({repair.id for repair in repairs}) != len(repairs):
        raise ValueError("duplicate validated area repair")
    if bool(subdivision) != bool(components_table):
        raise ValueError("an exact subdivision and its warehouse table are both required")
    if subdivision and any(repair.id == subdivision.id for repair in repairs):
        raise ValueError("a polygon cannot be repaired and subdivided in the same projection")
    values = ", ".join(
        f"STRUCT('{r.id}' AS id, '{r.country}' AS country, "
        f"'{r.original_sha256}' AS original_sha256, '{r.repaired_sha256}' AS repaired_sha256)"
        for r in repairs
    )
    parsed = f"""
    WITH reviewed AS (
        SELECT * FROM UNNEST(
            ARRAY<STRUCT<id STRING, country STRING, original_sha256 STRING,
                         repaired_sha256 STRING>>[{values}]
        )
    ),
    parsed AS (
        SELECT a.id, a.country, a.source_url, a.artifact_ordinal,
               LOWER(TO_HEX(SHA256(a.geometry))) AS original_sha256,
               SAFE.ST_GEOGFROMWKB(a.geometry, planar => TRUE) AS original,
               IF(r.original_sha256 = LOWER(TO_HEX(SHA256(a.geometry))),
                  SAFE.ST_GEOGFROMWKB(a.geometry, planar => TRUE, make_valid => TRUE),
                  NULL) AS repair,
               r.repaired_sha256 AS expected_repair
        FROM {_table(areas)} AS a LEFT JOIN reviewed AS r USING (id, country)
        WHERE a.is_land IS TRUE
    ),
    matched AS (
        SELECT *, IF(original IS NULL
                         AND expected_repair = LOWER(TO_HEX(SHA256(ST_ASBINARY(repair)))),
                     repair, NULL) AS approved_repair
        FROM parsed
    )
    """
    plain_areas = """
    SELECT m.id, m.country, m.source_url, m.artifact_ordinal, m.original_sha256,
           LOWER(TO_HEX(SHA256(ST_ASBINARY(approved_repair)))) AS repaired_sha256,
           CAST(NULL AS INT64) AS subdivision_ordinal,
           COALESCE(original, approved_repair) AS geog
    FROM matched AS m
    """
    if not subdivision or not components_table:
        return parsed + plain_areas

    return (
        parsed
        + f"""
    , components AS (
        SELECT *, SAFE.ST_GEOGFROMWKB(geometry, planar => TRUE) AS geog
        FROM {_table(components_table)}
    ),
    complete AS (
        SELECT id, country, original_sha256
        FROM components
        WHERE id = '{subdivision.id}' AND country = '{subdivision.country}'
              AND original_sha256 = '{subdivision.original_sha256}'
        GROUP BY id, country, original_sha256
        HAVING COUNT(*) = {subdivision.count}
               AND COUNT(DISTINCT component_ordinal) = {subdivision.count}
               AND LOWER(TO_HEX(SHA256(STRING_AGG(component_sha256, '' ORDER BY component_ordinal))))
                   = '{subdivision.ordered_components_sha256}'
               AND MIN(component_ordinal) = 0
               AND MAX(component_ordinal) = {subdivision.count - 1}
               AND COUNTIF(geog IS NULL OR ST_ISEMPTY(geog) OR ST_DIMENSION(geog) != 2
                           OR component_sha256 IS NULL
                           OR component_sha256 != LOWER(TO_HEX(SHA256(geometry)))) = 0
    ),
    accepted AS (
        SELECT m.id, m.country, m.source_url, m.artifact_ordinal, m.original_sha256
        FROM matched AS m JOIN complete USING (id, country, original_sha256)
        WHERE m.original IS NULL
    )
    """
        + plain_areas
        + """
    LEFT JOIN accepted AS a USING (id, country, original_sha256)
    WHERE a.id IS NULL
    UNION ALL
    SELECT a.id, a.country, a.source_url, a.artifact_ordinal, a.original_sha256,
           CAST(NULL AS STRING) AS repaired_sha256, c.component_ordinal, c.geog
    FROM accepted AS a JOIN components AS c USING (id, country, original_sha256)
    """
    )


def disputed_reference_sql(disputes: str) -> str:
    return f"""
    SELECT id, source_url, artifact_ordinal,
           SAFE.ST_GEOGFROMWKB(geometry, planar => TRUE) AS geog
    FROM {_table(disputes)}
    """


def boundary_quality_sql(areas: str, disputes: str) -> str:
    """Require complete, valid prepared reference shapes before projecting."""
    return f"""
    SELECT 'land' AS reference, COUNT(*) AS row_count,
           COUNTIF(country IS NULL OR NOT REGEXP_CONTAINS(country, r'^[A-Z]{{2}}$')
                   OR geog IS NULL OR ST_ISEMPTY(geog)
                   OR ST_DIMENSION(geog) != 2) AS unusable,
           COUNTIF(repaired_sha256 IS NOT NULL) AS repairs
    FROM {_table(areas)}
    UNION ALL
    SELECT 'disputes', COUNT(*),
           COUNTIF(geog IS NULL OR ST_ISEMPTY(geog) OR ST_DIMENSION(geog) != 1), 0
    FROM {_table(disputes)}
    """


def projection_sql(source: str, areas: str, disputes: str, first: int, stop: int) -> str:
    """Classify one physical slice while preserving every input feature and its geometry."""
    if type(first) is not int or type(stop) is not int or not 0 <= first < stop <= BUCKETS:
        raise ValueError("an exact nonempty ID-bucket slice is required")
    return f"""
    WITH scoped AS (
        SELECT *
        FROM {_table(source)}
        WHERE selector_id_bucket >= {first} AND selector_id_bucket < {stop}
    ),
    features AS (
        SELECT record_id,
               SAFE.ST_GEOGFROMWKB(JSON_VALUE(record_json, '$.geometry'), planar => TRUE) AS geog
        FROM scoped
    ),
    land AS (
        SELECT country, geog FROM {_table(areas)}
    ),
    disputed_lines AS (
        SELECT geog FROM {_table(disputes)}
    ),
    intersections AS (
        SELECT f.record_id,
               COUNT(DISTINCT a.country) AS countries,
               MIN(a.country) AS market,
               LOGICAL_OR(ST_COVERS(a.geog, f.geog)) AS entirely_within
        FROM features AS f JOIN land AS a ON ST_INTERSECTS(f.geog, a.geog)
        GROUP BY f.record_id
    ),
    disputed AS (
        SELECT DISTINCT f.record_id
        FROM features AS f JOIN disputed_lines AS b ON ST_INTERSECTS(f.geog, b.geog)
    ),
    classified AS (
        SELECT f.record_id, i.market,
               CASE
                   WHEN f.geog IS NULL OR ST_ISEMPTY(f.geog) THEN 'invalid_geometry'
                   WHEN d.record_id IS NOT NULL THEN 'disputed_boundary'
                   WHEN i.countries > 1 THEN 'multiple_markets'
                   WHEN i.countries = 1 AND i.entirely_within THEN 'assigned'
                   WHEN i.countries = 1 THEN 'partial_coverage'
                   ELSE 'outside_land'
               END AS market_scope_status
        FROM features AS f
        LEFT JOIN intersections AS i USING (record_id)
        LEFT JOIN disputed AS d USING (record_id)
    ),
    projected AS (
        SELECT s.* EXCEPT(record_json, record_sha256, country_codes),
               s.record_sha256 AS source_record_sha256,
               c.market_scope_status,
               IF(c.market_scope_status = 'assigned', c.market, NULL) AS selector_serving_market,
               CONCAT(SUBSTR(s.record_json, 1, LENGTH(s.record_json) - 1),
                      ',"serving_market":',
                      IF(c.market_scope_status = 'assigned', TO_JSON_STRING(c.market), 'null'),
                      '}}') AS record_json
        FROM scoped AS s JOIN classified AS c USING (record_id)
    )
    SELECT *, LOWER(TO_HEX(SHA256(record_json))) AS record_sha256,
           IF(selector_serving_market IS NULL, ARRAY<STRING>[], [selector_serving_market]) AS country_codes
    FROM projected
    """
