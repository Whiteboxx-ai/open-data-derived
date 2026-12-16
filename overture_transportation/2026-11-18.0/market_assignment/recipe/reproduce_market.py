"""Emit read-only queries and create-only BigQuery scripts for the public offer."""

from argparse import ArgumentParser
import json
from pathlib import Path

from market_scope import (
    ExactSubdivision,
    ValidatedRepair,
    _table,
    area_reference_sql,
    boundary_quality_sql,
    disputed_reference_sql,
    projection_sql,
)


def prepare(args):
    manifest = json.loads(args.pins.read_text())
    australian = manifest["australia_candidate"]
    russian = manifest["russia_candidate"]
    repair = ValidatedRepair(
        australian["id"], australian["country"], australian["original_sha256"], australian["repaired_sha256"],
    )
    subdivision = ExactSubdivision(
        russian["source_id"], "RU", russian["original_wkb_sha256"],
        russian["count"], russian["ordered_components_sha256"],
    )
    area_sql = area_reference_sql(args.areas, [repair], subdivision=subdivision, components_table=args.components)
    dispute_sql = disputed_reference_sql(args.disputes)
    quality = boundary_quality_sql(args.prepared_areas, args.prepared_disputes)
    counts = manifest["prepared_reference_warehouse_counts"]
    land = int(counts["land"])
    disputes = int(counts["dispute_lines"])
    repairs = int(counts["whole_polygon_repairs"])
    return f"""
CREATE TABLE {_table(args.prepared_areas)} CLUSTER BY geog AS {area_sql};
CREATE TABLE {_table(args.prepared_disputes)} CLUSTER BY geog AS {dispute_sql};
CREATE TEMP TABLE boundary_quality AS {quality};
ASSERT (
    SELECT COUNT(*) = 2 AND SUM(unusable) = 0
           AND COUNTIF(reference = 'land' AND row_count = {land} AND repairs = {repairs}) = 1
           AND COUNTIF(reference = 'disputes' AND row_count = {disputes} AND repairs = 0) = 1
    FROM boundary_quality
) AS 'Prepared boundary counts or geometry differ from the offer';
CREATE TABLE {_table(args.country_geography)} CLUSTER BY geog AS
SELECT country, ST_UNION_AGG(geog) AS geog FROM {_table(args.prepared_areas)} GROUP BY country;
"""


def main():
    parser = ArgumentParser(description=__doc__)
    modes = parser.add_subparsers(dest="mode", required=True)
    preparation = modes.add_parser("prepare", help="Read pinned inputs and create three reference tables")
    preparation.add_argument("pins", type=Path)
    for name in ("areas", "disputes", "components", "prepared_areas", "prepared_disputes", "country_geography"):
        preparation.add_argument(name, help="A fully qualified project.dataset.table name")
    projection = modes.add_parser("project", help="Emit the SELECT for one disjoint physical slice")
    for name in ("source", "country_geography", "prepared_disputes"):
        projection.add_argument(name, help="A fully qualified project.dataset.table name")
    projection.add_argument("first_bucket", type=int)
    projection.add_argument("stop_bucket", type=int)
    args = parser.parse_args()
    if args.mode == "prepare":
        print(prepare(args))
    else:
        print(projection_sql(
            args.source, args.country_geography, args.prepared_disputes, args.first_bucket, args.stop_bucket,
        ))


if __name__ == "__main__":
    main()
