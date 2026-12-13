"""Convert Natural Earth 1:110m US state boundaries into the Q9 map background.

Usage: python3 scripts/make_us_map.py path/to/ne_110m_admin_1_states_provinces.geojson
Source: https://github.com/nvkelso/natural-earth-vector (public domain).
"""

import json
import sys
from pathlib import Path


def project(point):
    longitude, latitude = point[:2]
    return (longitude + 125) * 760 / 59, (50 - latitude) * 400 / 26


def main(source):
    with open(source, encoding="utf-8") as file:
        features = json.load(file)["features"]

    paths = []
    for feature in features:
        properties = feature["properties"]
        if properties.get("admin") != "United States of America":
            continue
        if properties.get("name") in {"Alaska", "Hawaii", "Puerto Rico"}:
            continue
        geometry = feature["geometry"]
        polygons = [geometry["coordinates"]] if geometry["type"] == "Polygon" else geometry["coordinates"]
        rings = []
        for polygon in polygons:
            for ring in polygon:
                points = [project(point) for point in ring]
                rings.append("M" + "L".join(f"{x:.2f},{y:.2f}" for x, y in points) + "Z")
        paths.append(f'<path d="{"".join(rings)}"/>')

    assets = Path(__file__).resolve().parent.parent / "assets"
    assets.mkdir(exist_ok=True)
    palettes = [
        ("us-states.svg", "#e7f0f7", "#f3f5ef", "#a8b8c2"),
        ("us-states-dark.svg", "#172739", "#344d5f", "#9ab0c0"),
    ]
    for filename, water, land, boundary in palettes:
        (assets / filename).write_text(
            '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 400">'
            f'<rect width="760" height="400" fill="{water}"/>'
            f'<g fill="{land}" stroke="{boundary}" stroke-width="0.7" fill-rule="evenodd">'
            + "".join(paths)
            + "</g></svg>\n",
            encoding="utf-8",
        )


if __name__ == "__main__":
    main(sys.argv[1])
