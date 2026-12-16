"""Partition the pinned original Russia land polygon into planar grid pieces."""
from argparse import ArgumentParser
import base64
import hashlib
import json
from pathlib import Path

import shapely
from shapely.ops import unary_union

EXPECTED_SHAPELY = "2.1.2"
EXPECTED_GEOS = "3.13.1"

RU_ID = "ac63467c-e698-452a-bce3-0729d2974a7e"
RU_WKB = "080450382bade88f39abcc4e5fd263e5b2863a84613ba248c52025e7e3a869bd"


def polygon_bytes(polygon):
    return shapely.to_wkb(polygon, byte_order=1, output_dimension=2)


def split(original):
    mainland, *islands = shapely.get_parts(original)
    # Only the failed component is divided. Clip without simplifying; preserve
    # holes and all nonzero-area polygon pieces.
    pieces = [
        part
        for west in range(15, 180, 15)
        for south in range(40, 80, 10)
        for part in shapely.get_parts(mainland.intersection(shapely.box(west, south, west + 15, south + 10)))
        if part.geom_type == "Polygon" and part.area > 0
    ]
    if abs(sum(piece.area for piece in pieces) - mainland.area) > 1e-8:
        raise ValueError("grid pieces do not conserve the mainland area")
    difference = mainland.symmetric_difference(unary_union(pieces)).area
    if difference > 1e-8:
        raise ValueError("grid pieces do not preserve the mainland footprint")
    ordered = sorted(pieces, key=polygon_bytes)
    tile_difference = subdivide(ordered, 33, (135.0, 50.0, 150.0, 60.0), 1)
    coastal_difference = subdivide(ordered, 96, (138.0, 53.0, 139.0, 54.0), 0.0625)
    return [*ordered, *islands], difference, tile_difference, coastal_difference


def subdivide(parts, ordinal, bounds, step):
    original = parts[ordinal]
    if original.bounds != bounds:
        raise ValueError("the failing polygon bounds changed")
    west_edge, south_edge, east_edge, north_edge = bounds
    tiles = [
        part
        for x in range(round(west_edge / step), round(east_edge / step))
        for y in range(round(south_edge / step), round(north_edge / step))
        for part in shapely.get_parts(
            original.intersection(shapely.box(x * step, y * step, (x + 1) * step, (y + 1) * step))
        )
        if part.geom_type == "Polygon" and part.area > 0
    ]
    difference = original.symmetric_difference(unary_union(tiles)).area
    if difference > 1e-8 or abs(sum(tile.area for tile in tiles) - original.area) > 1e-8:
        raise ValueError("subdivision of this tile changed its footprint")
    parts[ordinal:ordinal + 1] = sorted(tiles, key=polygon_bytes)
    return difference


def main():
    if (shapely.__version__, shapely.geos_version_string) != (EXPECTED_SHAPELY, EXPECTED_GEOS):
        raise ValueError("use the pinned Shapely and GEOS versions")
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("land_parquet", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    import duckdb

    with duckdb.connect() as reader:
        (row,) = reader.execute(
            "SELECT geometry FROM read_parquet(?) WHERE id = ? AND is_land AND country = 'RU'",
            [str(args.land_parquet), RU_ID],
        ).fetchall()
    (original_bytes,) = row
    if hashlib.sha256(original_bytes).hexdigest() != RU_WKB:
        raise ValueError("the original Russia polygon changed")
    original = shapely.from_wkb(original_bytes)
    parts, difference, tile_difference, coastal_difference = split(original)
    output = args.output
    digests = []
    with output.open("w") as stream:
        for index, part in enumerate(parts):
            wkb = polygon_bytes(part)
            component_digest = hashlib.sha256(wkb).hexdigest()
            digests.append(component_digest)
            xmin, ymin, xmax, ymax = part.bounds
            values = {"id": RU_ID, "country": "RU", "original_sha256": RU_WKB,
                      "component_ordinal": index, "geometry": base64.b64encode(wkb).decode(),
                      "component_sha256": component_digest,
                      "xmin": xmin, "ymin": ymin, "xmax": xmax, "ymax": ymax}
            stream.write(json.dumps(values, separators=(",", ":")) + "\n")
    receipt = {"source_id": RU_ID, "original_wkb_sha256": RU_WKB, "count": len(parts),
               "sha256": hashlib.file_digest(output.open("rb"), "sha256").hexdigest(),
               "original_parts": len(shapely.get_parts(original)),
               "mainland_planar_difference_square_degrees": difference,
               "tile_planar_difference_square_degrees": tile_difference,
               "coastal_tile_planar_difference_square_degrees": coastal_difference,
               "ordered_components_sha256": hashlib.sha256("".join(digests).encode()).hexdigest()}
    print(json.dumps(receipt))



if __name__ == "__main__":
    main()
