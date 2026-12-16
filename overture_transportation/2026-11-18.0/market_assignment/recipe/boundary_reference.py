"""Reproduce the pinned Overture boundary extracts for the market projection."""
from argparse import ArgumentParser
from hashlib import file_digest, sha256
import json
from copy import deepcopy
from pathlib import Path
from tempfile import TemporaryDirectory
from urllib.parse import urlsplit
from urllib.request import urlopen

import duckdb

RELEASE = "2026-11-18.0"
PART_PREFIX = f"/release/{RELEASE}/theme=divisions/"
SELECTIONS = {
    "division_area": (
        "id, version, division_id, country, subtype, is_land, is_territorial, sources, geometry",
        "subtype IN ('country', 'dependency')",
    ),
    "division_boundary": (
        "id, version, subtype, division_ids, is_disputed, perspectives, sources, geometry",
        "subtype IN ('country', 'dependency') AND (is_disputed OR perspectives IS NOT NULL)",
    ),
}


def download_checked(part, member, path):
    url, size = part["url"], part["bytes"]
    location = urlsplit(url)
    if (
        location.scheme != "https"
        or location.netloc != "overturemaps-us-west-2.s3.us-west-2.amazonaws.com"
        or not location.path.startswith(PART_PREFIX + f"type={member}/")
        or location.query or location.fragment
    ):
        raise ValueError("Boundary archive URL lies outside the pinned release")
    digest = sha256()
    seen = 0
    with urlopen(url, timeout=90) as response, path.open("wb") as out:
        if response.geturl() != url or response.status != 200:
            raise ValueError("Publisher part HTTP identity changed")
        if int(response.headers["Content-Length"]) != size:
            raise ValueError("STAC file size differs from publisher response")
        etag = response.headers.get("ETag")
        while block := response.read(4 * 1024**2):
            seen += len(block)
            if seen > size:
                raise ValueError("Publisher exceeded its advertised size")
            digest.update(block)
            out.write(block)
    if seen != size or etag != part["etag"] or digest.hexdigest() != part["sha256"]:
        raise ValueError("Boundary archive size, identity, or checksum differs from the offer")


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("manifest", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    manifest = json.loads(args.manifest.read_text())
    if manifest["release"] != RELEASE or manifest["license"] != "ODbL-1.0":
        raise ValueError("Unsupported boundary edition or license")
    members = manifest["members"]
    if set(members) != set(SELECTIONS):
        raise ValueError("The offer must pin both boundary reference members")
    for name, count in {"division_area": 8, "division_boundary": 1}.items():
        items = members[name]["parts"]
        if len(items) != count or len({part["url"] for part in items}) != count:
            raise ValueError(f"{name} part roster differs from the pinned edition")
    if sum(part["bytes"] for receipt in members.values() for part in receipt["parts"]) > 10 * 1024**3:
        raise ValueError("Boundary source exceeds the pinned edition's download size limit")
    args.output.mkdir(exist_ok=False)
    reproduce(members, args.output)


def reproduce(members, output_dir):
    receipts = deepcopy(members)
    with TemporaryDirectory() as stage, duckdb.connect() as db:
        db.execute("SET enable_geoparquet_conversion=false")
        db.execute("CREATE TEMPORARY TABLE part_lineage(source_url VARCHAR)")
        for member, (columns, where) in SELECTIONS.items():
            output = output_dir / (member + ".parquet")
            selected_parts = []
            for ordinal, part in enumerate(receipts[member]["parts"]):
                raw = Path(stage) / "source.parquet"
                download_checked(part, member, raw)
                subset = Path(stage) / f"{member}-{ordinal}.parquet"
                db.execute("DELETE FROM part_lineage")
                db.execute("INSERT INTO part_lineage VALUES (?)", [part["url"]])
                db.read_parquet(str(raw), file_row_number=True).create_view("boundary_part", replace=True)
                db.execute(
                    f"""
                    COPY (
                        SELECT {columns}, file_row_number AS artifact_ordinal, source_url
                        FROM boundary_part CROSS JOIN part_lineage
                        WHERE {where}
                    ) TO ? (FORMAT PARQUET, COMPRESSION ZSTD)
                    """,
                    [str(subset)],
                )
                raw.unlink()
                retained = db.read_parquet(str(subset)).count("*").fetchall()[0][0]
                if retained != part["retained_rows"]:
                    raise ValueError(f"{member} part {ordinal} row count differs from the offer")
                selected_parts.append(str(subset))
            db.read_parquet(selected_parts).create_view("boundary_subsets", replace=True)
            db.execute("COPY boundary_subsets TO ? (FORMAT PARQUET, COMPRESSION ZSTD)", [str(output)])
            with output.open("rb") as data:
                receipts[member]["output_sha256"] = file_digest(data, "sha256").hexdigest()
            receipts[member]["rows"] = sum(p["retained_rows"] for p in receipts[member]["parts"])
            if receipts[member]["rows"] == 0:
                raise ValueError("No country or disputed boundary rows captured")
            print(member, receipts[member]["rows"], flush=True)
    (output_dir / "reference-receipt.json").write_text(json.dumps({"release": RELEASE, "license": "ODbL-1.0", "members": receipts}, indent=2))


if __name__ == "__main__":
    main()
