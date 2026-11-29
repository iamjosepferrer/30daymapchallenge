"""Day 29 data: ESA WorldCover 2021 across Europe's land, one pixel in 64 each way.

WorldCover maps the whole world's land in 10 m pixels, in 11 classes such as tree cover, cropland and built-up. Each
3° tile is a cloud-optimised GeoTIFF that also holds smaller copies of itself; this reads the copy with one pixel for
every 64 x 64 (0.0053°, about 600 m), which keeps the class of a 10 m pixel at the centre of each square. That's a
sample of 1 pixel in 4,096: plenty for shares by country, too coarse to measure single towns.

It reads every tile that touches Europe as defined below (the Arctic islands too), not just the map's frame, so the
shares count all of each country. Writes worldcover_64.npz next to this script (classes as WorldCover's codes, 0
where there's no tile). It's in the
repo, so day29_landcover.py runs without this step. Run it to rebuild it (it reads about 150 MB, in about ten minutes):
python 2026/day29_raster/extract_landcover.py
"""
import json
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import geopandas as gpd
import numpy as np
import rasterio
import requests
import shapely

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "common"))
from style import DATA_DIR, _download  # noqa: E402

BASE = "https://esa-worldcover.s3.eu-central-1.amazonaws.com/v200/2021"
COUNTRIES_10M = "https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/ne_10m_admin_0_countries.geojson"
SCOPE = {
    "United Kingdom", "Ireland", "France", "Spain", "Portugal", "Germany", "Netherlands",
    "Belgium", "Luxembourg", "Switzerland", "Austria", "Italy", "Denmark", "Norway", "Sweden",
    "Finland", "Iceland", "Estonia", "Latvia", "Lithuania", "Poland", "Czechia", "Slovakia",
    "Hungary", "Slovenia", "Croatia", "Bosnia and Herzegovina", "Republic of Serbia",
    "Montenegro", "Kosovo", "North Macedonia", "Albania", "Greece", "Bulgaria", "Romania",
    "Moldova", "Ukraine", "Belarus", "Russia", "Malta", "Jersey", "Andorra", "Liechtenstein",
    "Monaco", "San Marino", "Vatican", "Guernsey", "Isle of Man", "Faroe Islands", "Aland",
    "Gibraltar", "Cyprus", "Northern Cyprus",
}
STEP = 64  # read the overview with one pixel per 64 x 64
N = 36000 // STEP  # pixels per 3° tile at that size


def countries():
    """Natural Earth 10m countries, with Crimea moved to Ukraine (Natural Earth draws it with Russia)."""
    world = gpd.read_file(_download(COUNTRIES_10M, DATA_DIR / "ne_10m_admin_0_countries.geojson"))[["ADMIN", "geometry"]]
    world["geometry"] = world.geometry.buffer(0)
    crimea = shapely.box(32.3, 44.3, 36.65, 46.3)
    ru, ua = world.index[world.ADMIN == "Russia"][0], world.index[world.ADMIN == "Ukraine"][0]
    world.loc[ua, "geometry"] = world.geometry[ua].union(world.geometry[ru].intersection(crimea))
    world.loc[ru, "geometry"] = world.geometry[ru].difference(crimea)
    return world


def europe(world):
    """Europe as on Days 1, 6 and 25: the SCOPE countries west of 60°E, plus Turkey west of the Bosphorus."""
    by_name = lambda *names: world[world.ADMIN.isin(names)].geometry.union_all()
    thrace = next(part for part in by_name("Turkey").geoms if part.contains(shapely.Point(27.5, 41.5)))
    return by_name(*SCOPE).union(thrace).intersection(shapely.box(-32, 27, 60, 82))


def read(tile):
    with rasterio.open(f"/vsicurl/{BASE}/map/ESA_WorldCover_10m_2021_v200_{tile}_Map.tif", overview_level=5) as source:
        assert source.width == N, (tile, source.width)
        return tile, source.read(1)


def main():
    grid = DATA_DIR / "esa_worldcover_grid.geojson"
    if not grid.exists():
        grid.write_bytes(requests.get(f"{BASE}/esa_worldcover_grid.geojson", timeout=120).content)
    land = europe(countries())
    tiles = [f["properties"]["ll_tile"] for f in json.loads(grid.read_text())["features"]
             if shapely.geometry.shape(f["geometry"]).intersects(land)]
    lat0 = lambda t: int(t[1:3]) * (1 if t[0] == "N" else -1)
    lon0 = lambda t: int(t[4:7]) * (1 if t[3] == "E" else -1)
    west, south = min(map(lon0, tiles)), min(map(lat0, tiles))
    east, north = max(map(lon0, tiles)) + 3, max(map(lat0, tiles)) + 3
    mosaic = np.zeros(((north - south) // 3 * N, (east - west) // 3 * N), np.uint8)
    print(len(tiles), "tiles", flush=True)
    with ThreadPoolExecutor(8) as pool:
        for tile, data in pool.map(read, tiles):
            r, c = (north - lat0(tile) - 3) // 3 * N, (lon0(tile) - west) // 3 * N
            mosaic[r:r + N, c:c + N] = data
    np.savez_compressed(HERE / "worldcover_64.npz", classes=mosaic, west=west, north=north, step=3 / N)
    print("saved", mosaic.shape, flush=True)


if __name__ == "__main__":
    main()
