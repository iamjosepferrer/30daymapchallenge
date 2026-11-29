"""Day 29, Raster: what covers Europe's land, pixel by pixel.

ESA WorldCover 2021 maps the world's land in 10 m pixels, sorted into 11 classes. extract_landcover.py reads one
pixel in every 64 x 64 (about 600 m apart). The map draws one of them in every 1 km pixel of the image, so the colours
mix the way the land does.

The bars are chosen by a rule, not by hand: for each kind of land, the country where it covers the biggest share of
the land (inland water left out), among the countries with more than 10,000 km² of land. Iceland leads two kinds.

Europe is the same as on Days 1, 6 and 25: west of 60°E, plus Cyprus and Turkey west of the Bosphorus. Land outside
it is left plain. WorldCover's own check puts it right for 76.7% of pixels worldwide, so shares are rough.
"""
import base64
import io
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import rasterio
import rasterio.features
import shapely
from PIL import Image
from pyproj import Transformer

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "common"))

from style import C, Frame, byline, fade_defs, flush, footer, geom_path, page, save_png, text  # noqa: E402
from extract_landcover import SCOPE, countries, europe  # noqa: E402  (Europe and its borders, the same as the data step)

# WorldCover classes, grouped for the map: code -> (group, colour)
GROUPS = [("Trees", "#4F7A55", [10, 95]), ("Grass and pasture", "#B5C77E", [30]), ("Fields", "#E3C26A", [40]),
          ("Shrubs, moss, wetland", "#93A79A", [20, 90, 100]), ("Bare rock, sand, ice", "#E6DFD1", [60, 70]),
          ("Built-up", "#D2452B", [50]), ("Lakes and rivers", "#7E9CC4", [80])]
MIN_KM2 = 10_000  # countries with less land than this (Malta, Luxembourg, Cyprus...) are left out of the ranking

# 1. Data: WorldCover classes, and the country each pixel falls in
saved = np.load(HERE / "worldcover_64.npz")  # from extract_landcover.py
classes, west, north, step = saved["classes"], float(saved["west"]), float(saved["north"]), float(saved["step"])
grid = rasterio.transform.from_origin(west, north, step, step)
world = countries()
whole = europe(world)
parts = [(name, geom.intersection(whole)) for name, geom in zip(world.ADMIN, world.geometry) if name in SCOPE]
by_name = lambda *names: world[world.ADMIN.isin(names)].geometry.union_all()
parts.append(("Turkey west of the Bosphorus", whole.difference(by_name(*SCOPE))))
names = [name for name, _ in parts]
owner = rasterio.features.rasterize([(g, k + 1) for k, (_, g) in enumerate(parts) if not g.is_empty],
                                    out_shape=classes.shape, transform=grid, fill=0, dtype="uint8")  # 0 outside Europe
group_of = np.zeros(256, np.uint8)
for g, (_, _, codes) in enumerate(GROUPS):
    group_of[codes] = g + 1
# km² of each kind of land in each country, a band of rows at a time (a pixel's area shrinks towards the pole)
counts = np.zeros((len(names) + 1, len(GROUPS) + 1))
for r0 in range(0, classes.shape[0], 500):
    lat = north - (np.arange(r0, min(r0 + 500, classes.shape[0])) + 0.5) * step
    km2 = np.broadcast_to(((step * 111.32) ** 2 * np.cos(np.radians(lat)))[:, None], (len(lat), classes.shape[1]))
    code = owner[r0:r0 + 500].astype(np.int64) * (len(GROUPS) + 1) + group_of[classes[r0:r0 + 500]]
    counts += np.bincount(code.ravel(), km2.ravel(), minlength=counts.size).reshape(counts.shape)
counts = pd.DataFrame(counts[1:, 1:len(GROUPS)], index=names, columns=[label for label, _, _ in GROUPS[:-1]])
missing = (owner > 0) & (classes == 0)
assert missing.sum() < 1e-3 * (owner > 0).sum(), missing.sum()  # every bit of Europe's land has WorldCover pixels
counts.loc["Europe"] = counts.sum()
total = counts.sum(axis=1)  # land without inland water
print(total.round(-2).loc[["Europe", "Finland", "Norway", "Iceland", "Russia", "Netherlands", "Moldova"]].to_string())
shares = counts.div(total, axis=0).mul(100)
europe_shares = shares.loc["Europe"]
shares = shares[(total > MIN_KM2) & (shares.index != "Europe")]
table = pd.concat([shares, shares.loc[[]].reindex(["Europe"]).fillna(europe_shares)]).assign(land_km2=total.round(-2))
# The bars: the country with the highest share of each kind of land
leaders = shares.idxmax()
print(pd.DataFrame({"leader": leaders, "share": shares.max(), "runner-up": [shares[c].nlargest(2).index[1] for c in shares],
                    "runner-up share": [shares[c].nlargest(2).iloc[1] for c in shares]}).round(1).to_string())
assert list(leaders) == ["Finland", "Ireland", "Moldova", "Iceland", "Iceland", "Netherlands"]
BARS = list(dict.fromkeys(leaders))  # Iceland leads two kinds, so it gets one bar
LEADS = {country: [label for label, who in leaders.items() if who == country] for country in BARS}
shares = shares.loc[BARS]
shares.loc["Europe"] = europe_shares
print(shares.round(1).to_string())
trees_fi, grass_ie, fields_md = shares.loc["Finland", "Trees"], shares.loc["Ireland", "Grass and pasture"], shares.loc["Moldova", "Fields"]
bare_is, built_nl = shares.loc["Iceland", "Bare rock, sand, ice"], shares.loc["Netherlands", "Built-up"]
trees_eu, fields_eu, grass_eu, built_eu = (europe_shares[k] for k in ("Trees", "Fields", "Grass and pasture", "Built-up"))
assert [round(v) for v in (trees_fi, grass_ie, fields_md, bare_is, built_nl)] == [84, 84, 62, 37, 10]  # the dek and the bars
assert [round(v) for v in (trees_eu, fields_eu, grass_eu, built_eu)] == [47, 24, 22, 1]  # the title and the dek

# 2. Map: each image pixel takes the WorldCover pixel nearest its centre
MAP_TOP = 214
frame = Frame(2300000, 6900000, 1280000, 4810000, 0, 1080, MAP_TOP)
SCALE = 2
w, h = 1080 * SCALE, int(round(frame.ph * SCALE))
px, py = np.meshgrid(np.arange(w) + 0.5, np.arange(h) + 0.5)
plon, plat = Transformer.from_crs(3035, 4326, always_xy=True).transform(frame.x0 + px / (frame.k * SCALE), frame.y1 - py / (frame.k * SCALE))
r = np.clip(((north - plat) / step).astype(int), 0, classes.shape[0] - 1)
c = np.clip(((plon - west) / step).astype(int), 0, classes.shape[1] - 1)
g = np.where(owner[r, c] > 0, group_of[classes[r, c]], 0)
palette = np.array([[0, 0, 0]] + [[int(col[k:k + 2], 16) for k in (1, 3, 5)] for _, col, _ in GROUPS], np.uint8)
img = np.zeros((h, w, 4), np.uint8)
img[..., :3] = palette[g]
img[..., 3] = np.where(g > 0, 255, 0)
buffer = io.BytesIO()
Image.fromarray(img, "RGBA").save(buffer, "PNG", optimize=True)
uri = base64.b64encode(buffer.getvalue()).decode()
countries = world.to_crs(3035)
land = countries.geometry.intersection(frame.box()).union_all()
svg = [f'<clipPath id="map"><rect x="0" y="{MAP_TOP}" width="1080" height="{frame.ph:.0f}"/></clipPath><g clip-path="url(#map)">',
       f'<path d="{geom_path(land, frame)}" fill="{C["ctxl"]}"/>',
       f'<image x="0" y="{MAP_TOP}" width="1080" height="{h / SCALE:.1f}" href="data:image/png;base64,{uri}" style="image-rendering:pixelated"/>',
       fade_defs(), f'<rect x="0" y="{MAP_TOP}" width="1080" height="24" fill="url(#fade-top)"/>',
       f'<rect x="0" y="{MAP_TOP + frame.ph - 30:.0f}" width="1080" height="30" fill="url(#fade-bottom)"/>', "</g>"]

# Legend over the Atlantic, top left
LX, LY = 60, MAP_TOP + 78
svg.append(text(flush("W", 17, 700, LX), LY, "What covers the land", 17, 700))
for k, (label, colour, _) in enumerate(GROUPS):
    yy = LY + 26 + k * 21
    svg.append(f'<rect x="{LX + 1}" y="{yy - 12}" width="14" height="14" fill="{colour}"/>')
    svg.append(text(LX + 24, yy, label, 14, 400, C["ink2"]))

# 3. Bars: each country's land, split by what covers it
TOP = MAP_TOP + frame.ph + 24
svg.append(text(flush("W", 19, 700), TOP, "What covers the land: Europe, and the country that leads each kind (outlined)", 19, 700))
X0, WIDTH = 170, 850
lead = []
ROWS = ["Europe"] + BARS
for k, country in enumerate(ROWS):
    yy = TOP + 14 + k * 24 + (10 if k else 0)  # a gap between Europe and the countries
    svg.append(text(flush(country, 14, 800 if k == 0 else 600), yy + 13, country, 14, 800 if k == 0 else 600, C["ink"]))
    x = X0
    for (label, colour, _), share in zip(GROUPS[:-1], shares.loc[country]):
        width = WIDTH * share / 100
        svg.append(f'<rect x="{x:.1f}" y="{yy}" width="{max(width - 1, 0):.1f}" height="17" fill="{colour}"/>')
        if label in LEADS.get(country, []):
            lead.append(f'<rect x="{x + 0.5:.1f}" y="{yy + 0.5}" width="{max(width - 2, 0):.1f}" height="16" fill="none" stroke="{C["ink"]}" stroke-width="2"/>')
        if width > 46:
            ink = "#FFFFFF" if label in ("Trees", "Built-up") else C["ink"]
            svg.append(text(x + 6, yy + 13, f"{share:.0f}%", 13, 700, ink))
        x += width
svg += lead
BASE = TOP + 24 + len(ROWS) * 24

# 4. Headline, dek, byline and footer
HEAD = [(86, f"Europe is {trees_eu:.0f}% trees and only {built_eu:.0f}% built-up", 46, 800, C["ink"]),
        (130, f"Fields cover {fields_eu:.0f}% of its land and grass {grass_eu:.0f}%. The bars add the country with the most of each kind", 22, 400, C["ink2"]),
        (158, f"among those over 10,000 km², from Finland ({trees_fi:.0f}% trees) to the Netherlands ({built_nl:.0f}% built-up).", 22, 400, C["ink2"])]
for yy, words, size, weight, colour in HEAD:
    svg.append(text(flush(words, size, weight), yy, words, size, weight, colour))
svg.append(byline(196, "30DayMapChallenge #29: Raster").replace('font-size="20"', 'font-size="18"').replace('x="60.0"', f'x="{flush("M", 18, 600):.1f}"'))
svg += footer([
    ("Method:", "one 10 m pixel every 600 m, so shares are estimates. Shares leave out lakes and rivers. Grass includes pasture. WorldCover is right for about "
                "77% of pixels worldwide. Europe runs to 60°E, with Cyprus and Turkey west of the Bosphorus."),
    ("Source:", "ESA WorldCover 10 m 2021 v200 (Zanaga et al., 2022, CC BY 4.0). Borders: Natural Earth."),
], x=round(flush("M", 17, 700), 1), y=BASE + 28, width=960, size=17, line_height=20)
save_png(page("".join(svg)), HERE / "day29_landcover.png")
# Every country in the ranking, and Europe, with its land in km² (lakes and rivers left out)
table.rename(index={"Russia": "Russia, west of 60°E"}).round(1).sort_values("land_km2", ascending=False).rename_axis("country").to_csv(HERE / "land_cover_shares.csv")
