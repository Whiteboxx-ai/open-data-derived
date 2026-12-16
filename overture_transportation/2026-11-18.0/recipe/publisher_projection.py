"""Pinned worldwide Transportation inventory and per-shard native conversion.

The Places mirror reads a rolling BigQuery table and selects US addresses. The
transportation input is the complete pair of STAC GeoParquet collections. Keep
each original object as the immutable native archive and address rows by their
zero-based physical Parquet position.
"""

from __future__ import annotations

import hashlib
import json
import os
import re
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from tempfile import TemporaryDirectory
from typing import Any

import duckdb
import httpx

SOURCE = "overture_transportation"
RELEASE = "2026-11-18.0"
SCHEMA = "2.0.0"
STAC = "https://stac.overturemaps.org"
S3 = "https://overturemaps-us-west-2.s3.us-west-2.amazonaws.com"
LICENSE = "ODbL-1.0"
ATTRIBUTION = "© OpenStreetMap contributors, Overture Maps Foundation"
BUCKETS = 1024
ARCHIVE_ROOT = f"{S3}/release/{RELEASE}/theme=transportation/"
COLUMNS = {
    "segment": (
        "id",
        "names",
        "subtype",
        "class",
        "subclass",
        "subclass_rules",
        "connectors",
        "road_surface",
        "road_flags",
        "rail_flags",
        "width_rules",
        "level_rules",
        "access_restrictions",
        "speed_limits",
        "prohibited_transitions",
        "routes",
        "destinations",
        "sources",
        "geometry",
        "version",
        "bbox",
    ),
    "connector": ("id", "sources", "geometry", "version", "bbox"),
}
GEOMETRY = {"segment": "LineString", "connector": "Point"}


def _json(client: httpx.Client, url: str) -> tuple[dict[str, Any], str]:
    with client.stream("GET", url) as response:
        response.raise_for_status()
        payload = bytearray()
        for chunk in response.iter_bytes(64 * 1024):
            payload.extend(chunk)
            if len(payload) > 2 * 1024**2:
                raise ValueError("Overture STAC document exceeds 2 MiB")
    return json.loads(payload), hashlib.sha256(payload).hexdigest()


def capture_inventory() -> dict[str, Any]:
    """Read complete publisher metadata, without accessing any data objects."""
    result: dict[str, Any] = {"release": RELEASE, "schema": SCHEMA, "collections": {}}
    with httpx.Client(
        timeout=30, headers={"User-Agent": "Whiteboxx public-source ingestion"}
    ) as client:
        latest, root_hash = _json(client, STAC + "/catalog.json")
        result.update(latest_when_read=latest["latest"], root_sha256=root_hash)
        theme = f"{STAC}/{RELEASE}/transportation"
        _, result["theme_catalog_sha256"] = _json(client, theme + "/catalog.json")
        for member, columns in COLUMNS.items():
            collection_url = f"{theme}/{member}/collection.json"
            collection, collection_hash = _json(client, collection_url)
            links = [link["href"] for link in collection["links"] if link["rel"] == "item"]
            if (
                collection["id"] != member
                or collection["license"] != LICENSE
                or collection["schema:version"] != SCHEMA
                or collection["geoparquet:version"] != "1.1.0"
                or collection["table:primary_geometry"] != "geometry"
                or tuple(c["name"] for c in collection["table:columns"]) != columns
                or len(links) != collection["partition:file_count"]
                or len(links) != len(set(links))
                or not links
            ):
                raise ValueError(f"Unexpected Overture collection metadata for {member}")

            def inspect(
                url: str, member: str = member, collection_url: str = collection_url
            ) -> dict[str, Any]:
                match = re.fullmatch(re.escape(f"{theme}/{member}/") + r"(\d{5})/\1\.json", url)
                if not match:
                    raise ValueError("Unexpected Overture item URL")
                item, digest = _json(client, url)
                if item["id"] != match[1] or not any(
                    link["rel"] == "collection" and link["href"] == collection_url
                    for link in item["links"]
                ):
                    raise ValueError("Overture item does not belong to the requested collection")
                asset = item["assets"]["aws"]
                prefix = f"{S3}/release/{RELEASE}/theme=transportation/type={member}/"
                if not re.fullmatch(
                    re.escape(prefix) + rf"part-{match[1]}-[0-9a-f-]+-c\d+\.zstd\.parquet",
                    asset["href"],
                ):
                    raise ValueError("Overture asset is outside the pinned edition or member")
                rows = item["properties"]["num_rows"]
                size = asset["file:size"]
                groups = item["properties"]["num_row_groups"]
                if any(type(value) is not int or value <= 0 for value in (rows, size, groups)):
                    raise ValueError("Overture item is missing positive inventory totals")
                return {
                    "id": item["id"],
                    "stac_sha256": digest,
                    "url": asset["href"],
                    "s3_uri": asset["alternate"]["s3"]["href"],
                    "rows": rows,
                    "bytes": size,
                    "row_groups": groups,
                    "bbox": item["bbox"],
                }

            with ThreadPoolExecutor(max_workers=8) as workers:
                items = list(workers.map(inspect, sorted(links)))
            rows = sum(item["rows"] for item in items)
            if (
                rows != collection["table:row_count"]
                or rows != collection["features"]
                or len({item["url"] for item in items}) != len(items)
            ):
                raise ValueError(f"Overture {member} inventory does not reconcile")
            result["collections"][member] = {
                "url": collection_url,
                "sha256": collection_hash,
                "license": LICENSE,
                "world_extent": collection["extent"]["spatial"]["bbox"][0],
                "rows": rows,
                "bytes": sum(item["bytes"] for item in items),
                "columns": collection["table:columns"],
                "items": items,
            }
    return result


def convert(
    *,
    member: str,
    publisher_url: str,
    parquet: Path,
    output: Path,
    archive_uri: str,
    generation: int,
    expected_rows: int,
) -> dict[str, int]:
    """Convert one independently retained GeoParquet shard without changing topology or geometry.

    This step reads a single staged file, writes a create-only Zstandard Parquet shard
    and performs no network operations. The caller owns the archive receipt and
    must reconcile its checksum and generation with the original publisher object.
    """
    columns = COLUMNS[member]
    if (
        not archive_uri.startswith(ARCHIVE_ROOT)
        or not archive_uri.endswith("/" + publisher_url.rsplit("/", 1)[-1])
        or not output.name.endswith(".parquet")
        or ".." in archive_uri.split("/")
        or type(generation) is not int
        or generation < 1
        or type(expected_rows) is not int
        or expected_rows < 1
        or not publisher_url.startswith(
            f"{S3}/release/{RELEASE}/theme=transportation/type={member}/"
        )
    ):
        raise ValueError(
            "An exact publisher part and generation-pinned private archive are required"
        )
    if output.exists():
        raise FileExistsError(output)

    with duckdb.connect() as db:
        db.execute("SET enable_geoparquet_conversion=false")
        metadata = db.execute(
            "SELECT decode(value) FROM parquet_kv_metadata(?) WHERE key = 'geo'::BLOB",
            [str(parquet)],
        ).fetchall()
        if len(metadata) != 1:
            raise ValueError("A GeoParquet geometry declaration is required")
        geo = json.loads(metadata[0][0])
        geom = geo.get("columns", {}).get("geometry", {})
        if (
            geo.get("version") != "1.1.0"
            or geo.get("primary_column") != "geometry"
            or geom.get("encoding") != "WKB"
            or geom.get("geometry_types") != [GEOMETRY[member]]
            or "crs" in geom  # This edition uses the GeoParquet default OGC:CRS84.
        ):
            raise ValueError("Unexpected Overture GeoParquet encoding, type or CRS")
        relation = db.read_parquet(str(parquet), file_row_number=True)
        if tuple(relation.columns) != (*columns, "file_row_number"):
            raise ValueError(f"Unexpected physical Parquet schema for {member}")
        relation.create_view("publisher_rows")
        db.execute(
            """CREATE TEMP TABLE lineage (
                publisher_url VARCHAR, archive_uri VARCHAR, generation BIGINT
            )"""
        )
        db.execute("INSERT INTO lineage VALUES (?, ?, ?)", [publisher_url, archive_uri, generation])
        published = ", ".join(
            'geometry := hex("geometry")' if col == "geometry" else f'"{col}" := "{col}"'
            for col in columns
        )
        topology_field = ""
        invalid_topology = "FALSE"
        if member == "segment":
            topology_field = """
                , connector_position_check := CASE
                    WHEN connectors IS NULL OR len(connectors) < 2 THEN 'too_few_references'
                    WHEN len(list_filter(connectors, lambda c:
                        c IS NULL OR c.connector_id IS NULL OR c.connector_id = ''
                        OR c.at IS NULL OR NOT (c.at BETWEEN 0.0 AND 1.0))) > 0
                        THEN 'invalid_reference'
                    WHEN NOT list_has_all(list_transform(connectors, lambda c: c.at), [0.0, 1.0])
                        THEN 'missing_endpoint'
                    ELSE 'positions_pass'
                END
            """
            invalid_topology = (
                "json_extract_string(record_json, '$.connector_position_check') != 'positions_pass'"
            )
        db.execute(f"""
            CREATE TEMP VIEW encoded AS
            SELECT id, file_row_number, geometry, to_json(struct_pack(
                {published}, license := '{LICENSE}', attribution := '{ATTRIBUTION}' {topology_field}
            ))::VARCHAR AS record_json
            FROM publisher_rows
        """)
        geometry_byte = {"segment": "02", "connector": "01"}[member]
        qc = db.execute(
            f"""SELECT count(*), coalesce(sum(strlen(record_json)), 0),
                      coalesce(max(strlen(record_json)), 0),
                      count(*) FILTER (WHERE id IS NULL OR id = ''),
                      count(*) FILTER (WHERE geometry IS NULL OR
                          upper(hex(geometry)[1:10]) NOT IN ('01{geometry_byte}000000', '00000000{geometry_byte}')),
                      count(*) FILTER (WHERE {invalid_topology})
               FROM encoded"""
        ).fetchone()
        assert qc is not None
        rows, json_bytes, max_record_bytes, invalid_ids, invalid_geometry, bad_topology = qc
        if (
            rows != expected_rows
            or invalid_ids
            or invalid_geometry
            or max_record_bytes > 8 * 1024**2
        ):
            raise ValueError(
                f"Overture conversion QC failed: rows={rows}/{expected_rows}, "
                f"invalid_ids={invalid_ids}, invalid_geometry={invalid_geometry}, "
                f"max_record_bytes={max_record_bytes}"
            )
        # Power-of-two modulus over the low bits of the reader's unsigned SHA-256 prefix.
        db.execute(f"""
            CREATE TEMP VIEW normalized AS
            SELECT '{SOURCE}' AS source_id, '{RELEASE}' AS release_id,
                   concat('{RELEASE}:{member}:', id) AS record_id, id AS native_id,
                   'publisher_native_key' AS identifier_kind, '{member}' AS record_kind,
                   id AS title, publisher_url AS source_url, archive_uri AS artifact_uri,
                   NULL::VARCHAR AS source_updated_at, []::VARCHAR[] AS country_codes,
                   []::VARCHAR[] AS entity_ids, id AS search_text,
                   '{member}' AS artifact_member, file_row_number AS artifact_ordinal,
                   generation AS artifact_generation, sha256(record_json) AS record_sha256,
                   (('0x' || substr(sha256(id), 13, 4))::INTEGER % {BUCKETS}) AS selector_id_bucket,
                   record_json
            FROM encoded CROSS JOIN lineage
        """)
        with TemporaryDirectory(dir=output.parent) as staging:
            staged = Path(staging) / "rows.parquet"
            db.execute("COPY normalized TO ? (FORMAT PARQUET, COMPRESSION ZSTD)", [str(staged)])
            os.link(staged, output)
    return {
        "rows": rows,
        "record_json_bytes": json_bytes,
        "max_record_json_bytes": max_record_bytes,
        "connector_position_issues": bad_topology,
    }


def main() -> None:
    import argparse

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest", type=Path)
    parser.add_argument("member", choices=COLUMNS)
    parser.add_argument("part")
    parser.add_argument("publisher_parquet", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    manifest = json.loads(args.manifest.read_text())
    if (manifest["release"], manifest["schema"]) != (RELEASE, SCHEMA):
        raise ValueError("unsupported Overture edition or schema")
    (part,) = [p for p in manifest["members"][args.member]["files"] if p["id"] == args.part]
    if args.publisher_parquet.stat().st_size != part["size_bytes"]:
        raise ValueError("publisher part size mismatch")
    with args.publisher_parquet.open("rb") as source:
        if hashlib.file_digest(source, "sha256").hexdigest() != part["sha256"]:
            raise ValueError("publisher part checksum mismatch")
    print(json.dumps(convert(
        member=args.member, publisher_url=part["url"], parquet=args.publisher_parquet,
        output=args.output, archive_uri=part["url"], generation=1,
        expected_rows=part["row_count"],
    )))


if __name__ == "__main__":
    main()
