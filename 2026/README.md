# 30DayMapChallenge 2026

One map a day about Europe, each built around a clear finding.

- [Day 1, Points: half of Europe's city dwellers live in just 80 urban areas](#day-1-points)
- [Day 2, Lines: Europe's biggest port is the nearest one for under 4% of city dwellers](#day-2-lines)
- [Day 3, Polygons: half of Europe's tourist nights happen in just 102 of its 1,247 regions](#day-3-polygons)
- [Day 4, Clusters: a third of the land in the EU, Norway and Switzerland is just three empty patches](#day-4-clusters)
- [Day 5, Senses, Sight: Spain gets two total eclipses in a row, but Madrid and Barcelona miss both](#day-5-senses-sight)
- [Day 6, Vintage: half of Europe's people live on land Rome once ruled](#day-6-vintage)
- [Day 7, 10 minute map: the EU's farthest point from the sea is 660 km inland, in Slovakia](#day-7-10-minute-map)
- [Day 8, Utopia: only 3% of people in the EU already breathe the air of a cleaner future](#day-8-utopia)
- [Day 9, Urban-rural: most of the EU is set to have fewer people in 2050 than it has today](#day-9-urban-rural)
- [Day 10, Prompting only: 5 AIs drew Europe from memory, and ChatGPT and Claude got 91% right](#day-10-prompting-only)
- [Day 11, Senses, Sound: almost half of people in EU cities live with road noise louder than WHO advises](#day-11-senses-sound)
- [Day 12, Power: the Netherlands has the most solar panels per person in the EU](#day-12-power)
- [Day 13, Interactions: the 10 biggest Erasmus flows run between four countries](#day-13-interactions)
- [Day 14, Borgesian map: European rivers by the sea they end in](#day-14-borgesian-map)
- [Day 15, Inside out: The EU has more sea than land](#day-15-inside-out)
- [Day 16, Collaborative map: More than 8 in 10 EU regions gained people through migration in 2024](#day-16-collaborative-map)
- [Day 17, Light & dark: On the shortest day, the sun rises 51 minutes later in Madrid than in Warsaw](#day-17-light--dark)
- [Day 18, NULL: The countries that scored zero points at Eurovision](#day-18-null)
- [Day 19, Smell: Where the EU's 255 protected cheeses are made](#day-19-smell)
- [Day 20, Hexagons: Small hexagons, big crowds: where the EU's people pack in](#day-20-hexagons)
- [Day 21, OpenStreetMap: Every cycle path that volunteers have mapped in OpenStreetMap](#day-21-openstreetmap)
- [Day 22, Projections: Finland looks twice as big as Spain on a flat web map](#day-22-projections)
- [Day 23, Senses: Taste: Where wine ends and beer begins](#day-23-senses-taste)
- [Day 24, Network: Europe drawn only by its power lines](#day-24-network)
- [Day 25, Is this a map?: Europe's population in 132 lines](#day-25-is-this-a-map)
- [Day 26, Water: Rome gets more rain than London, on far fewer days](#day-26-water)
- [Day 27, New tool: If GDP drew the map of Europe...](#day-27-new-tool)
- [Day 28, Senses: Feeling: 80 million people in Europe now get a month of nights above 20°C](#day-28-senses-feeling)
- [Day 29, Raster: Europe is 47% trees and only 1% built-up](#day-29-raster)
- [Data sources and licenses](#data-sources-and-licenses)
- [How to recreate the maps](#how-to-recreate-the-maps)

**How these maps are made:** each map uses public data and is built in Python, then drawn as SVG and exported to PNG with a headless browser. I direct the analysis and the editing, and Claude helps build the code and maps. For Day 10, as that day's theme requires, the map itself comes entirely from prompting: five AI chats drew it, and only the scoring and the final design layer are done in code.

---

## Day 1: Points

![Half of Europe's city dwellers live in just 80 urban areas](day01_points/day01_points.png)

### What it shows

Europe has 1,100 urban centres with 50,000 or more people, home to 288 million people in 2025. Half of them live in the largest 80. The bar adds the wider picture: most Europeans live outside these urban centres altogether.

| Group | People in 2025 | Share of Europe |
| --- | --- | --- |
| 80 largest urban centres | 144.3 million | 20.5% |
| Other 1,020 urban centres | 144.2 million | 20.5% |
| Everyone else | 415.0 million | 59.0% |
| **Europe** | **703.5 million** | **100%** |

The map rounds these to "about 20%" and "about 60%", because the total depends on how coastal grid cells are handled. See the limitations below.

### What counts as a city here

The map uses urban centres as defined by the European Commission's Joint Research Centre (JRC): contiguous 1 km grid cells with at least 1,500 inhabitants per km² and at least 50,000 people in total. This follows where people actually live, not municipal borders. For example, Essen, Duisburg, Bochum and seven neighbouring Ruhr towns count as one urban centre of 2.7 million. In the same way, Paris on the map is its whole dense area of 9.3 million people, while the city of Paris itself has about 2.1 million.

### How it was made

1. **Load the urban centres** from GHS-UCDB R2024A V1.2, using the Europe region file and its 2025 population estimates.
2. **Limit the area** to centres west of 60°E, which removes 65 centres in Russia and leaves 1,100.
3. **Rank by population** and add up the shares. The largest 79 centres hold 49.78% of the total and the largest 80 hold 50.01%, so the blue group is 80.
4. **Calculate Europe's total** from the GHS-POP R2023A grid (30 arcsecond resolution, 2025) for the same countries west of 60°E, using Natural Earth 1:10m boundaries.
5. **Draw one circle per centre** in the ETRS89-LAEA projection (EPSG:3035), with circle area proportional to population.

### Limitations

- Turkey and Cyprus are not in this Europe dataset, so Istanbul is not on the map.
- Urban centres are split at national borders, so a cross-border urban area can appear as two centres.
- The Canaries, Madeira and centres at the far edges of Russia are counted but fall outside the map frame.
- Europe's total ranges from about 699 to 710 million depending on how coastal grid cells are treated. The published figure counts every cell that touches a 1:10m boundary. The shares barely move across that range.
- Population figures for 2025 are modelled estimates, not census counts.

**Files:** [`day01_points.py`](day01_points/day01_points.py) draws the map, [`compute_europe_population.py`](day01_points/compute_europe_population.py) calculates the total, [`europe_population.csv`](day01_points/europe_population.csv) stores it, and [`results.csv`](day01_points/results.csv) lists every centre with its rank.

---

## Day 2: Lines

![Europe's biggest port is the nearest one for under 4% of city dwellers](day02_lines/day02_lines.png)

### What it shows

Rotterdam handles 21% of the containers across Europe's top 10 container ports, but it is the fastest to reach for only 3.4% of the 211 million people living in the urban centres covered here. Hamburg is the fastest to reach for 23%, and Antwerp-Bruges and Felixstowe for 20% each.

| Port | Containers, 2025 (TEU) | Share of containers | Share of people nearest |
| --- | ---: | ---: | ---: |
| Rotterdam | 14,244,954 | 21.0% | 3.4% |
| Antwerp-Bruges | 13,630,000 | 20.1% | 20.1% |
| Hamburg | 8,300,000 | 12.2% | 23.2% |
| Valencia | 5,662,661 | 8.3% | 5.4% |
| Bremerhaven | 4,900,000 | 7.2% | 0.7% |
| Algeciras | 4,738,146 | 7.0% | 3.6% |
| Piraeus | 4,641,295 | 6.8% | 8.4% |
| Gioia Tauro | 4,490,566 | 6.6% | 6.6% |
| Barcelona | 3,726,624 | 5.5% | 8.8% |
| Felixstowe | 3,510,413 | 5.2% | 19.8% |

TEU means twenty-foot equivalent unit, the standard measure of container volume. Both share columns are out of the top 10 ports only.

**The main caveat:** this measures geography, not trade. Real cargo also follows rivers, rail and shipping contracts, and that gap is the point of the map. Geography alone doesn't explain why Rotterdam is the biggest.

### How it was made

1. **Choose the ports:** the top 10 European container ports by 2025 TEU, saved in [`ports.csv`](day02_lines/ports.csv).
2. **Choose the cities:** 815 urban centres from GHS-UCDB R2024A V1.2, holding 211 million people.
3. **Find each city's nearest port:** the OSRM table service returns car driving times from every city to all 10 ports, and the shortest time wins.
4. **Download the routes:** the OSRM route service returns the full road geometry from each city to its port.
5. **Check the routes:** four cities in Romania and Moldova (Bălți, Rybnitsa, Suceava and Botoșani) had routes crossing Ukraine, which is left out of the analysis, so they go to their next-nearest port with a route that avoids it. All four end up at Piraeus.
6. **Merge shared roads:** routes are snapped to a 1.5 km grid in EPSG:3035, and each road segment adds up the population of every city routed through it.
7. **Draw the lines:** width grows with the square root of population, and colour follows the port that most of those people route to.

### Limitations

- **Cars, not trucks:** driving times come from OSRM's car profile, and routes can include ferries. They ignore traffic, border checks and truck rules.
- **Left out:** Russia, Belarus and Ukraine, because road freight there is disrupted, and Iceland, the Canaries, Madeira and the Azores. Turkey and Cyprus are not in this dataset.
- **Ceuta and Melilla:** OSRM starts these two routes on the Spanish mainland instead of in the city, so their lines and times are approximate. Together they are under 0.1% of the people covered.
- **Port locations:** each port is a single approximate point at a major container terminal. Measuring from Rotterdam's Waalhaven instead of Maasvlakte raises its share from 3.4% to 3.7%, so "under 4%" holds either way.
- **Port figures:** they come from Wikipedia's list, compiled from port authorities and other published sources, not from one official dataset. Bremerhaven uses the figure for the Ports of Bremen, which also covers Bremen.
- **Road data changes:** the routes reflect OpenStreetMap as served by OSRM in November 2026, so a new download can shift the numbers slightly.

**Files:** [`day02_lines.py`](day02_lines/day02_lines.py) does everything, [`results.csv`](day02_lines/results.csv) lists each city's port, driving time and distance, and [`port_summary.csv`](day02_lines/port_summary.csv) holds the shares above.

---

## Day 3: Polygons

![Half of Europe's tourist nights happen in just 102 of its 1,247 regions](day03_polygons/day03_polygons.png)

### What it shows

Europe's registered tourist accommodation recorded 3.28 billion nights in 2025. Half of them happened in just 102 of 1,247 regions, which are home to 24% of residents. A quarter happened in only 28 regions. Tourism pressure is not a European problem but a very local one, and the map shows where.

| Rank | Region | Nights in 2025 (million) |
| ---: | --- | ---: |
| 1 | Rome | 56.0 |
| 2 | Mallorca | 55.0 |
| 3 | Paris | 47.3 |
| 4 | Barcelona | 41.3 |
| 5 | Venice | 38.6 |
| 6 | South Tyrol (Bolzano) | 38.2 |
| 7 | Tenerife | 35.3 |
| 8 | Alicante | 34.0 |
| 9 | Madrid | 33.0 |
| 10 | Málaga | 30.6 |

Paris alone hosts more nights than the whole of Ireland (42 million), and Mallorca more than all of Belgium (46 million). Of the 28 regions that host a quarter of all nights, 9 are in Spain and 6 in Italy.

### How it was made

1. **Get nights spent** from Eurostat's `tour_occ_nin3` table for 2025: all guests in hotels, holiday and short-stay accommodation and campsites, for NUTS 3 regions.
2. **Rank the regions** by nights and add up their shares until they reach a quarter and then half of the total.
3. **Join to boundaries** from GISCO's NUTS 2024 file at 1:10 million. All 1,247 regions matched.
4. **Draw the map** in EPSG:3035 at the same scale as Day 2, with the 28 quarter regions in blue (18.4 million nights or more), the next 74 in light blue (7.2 to 18.1 million), and every other region unfilled (under 7.2 million). Five regions are outlined and labelled with their nights: Rome, Mallorca, Paris, Barcelona and Venice. The city of Paris is only a few pixels wide at this scale, so it is also shown in a magnifying lens. The Canary Islands and Madeira are in insets at the same scale, because Tenerife and Gran Canaria rank in the top 28 and Madeira 71st. No other overseas region makes the top 102: the Azores rank 273rd and France's overseas regions 445th or lower.

### Limitations

- **Registered accommodation only:** unregistered rentals, and stays with friends and family, are missing, so real tourist numbers are higher in some places.
- **All overnight guests count:** "tourists" includes domestic guests and business travellers, which is part of why Paris, Madrid and Berlin rank high.
- **Regions differ in size:** NUTS 3 regions range from German districts to large Nordic areas. A big region can reach the top half with moderate pressure, and a small one needs intense pressure, so this map shows where nights concentrate, not how crowded a place feels. The earlier version of this map, in the repo's history, showed nights per resident instead.
- **No data:** the UK, Turkey, Bosnia and Herzegovina, Kosovo, North Macedonia, Moldova, Ukraine, Belarus and Russia are not covered for 2025.
- **Svalbard left out:** Svalbard and Jan Mayen (0.2 million nights) have no boundaries in the NUTS 2024 file, so the 1,247 regions exclude them. This changes no figure on the map.
- **Not drawn:** the Azores, France's overseas regions, Madeira's uninhabited Savage Islands, Iceland and the far north are counted but not drawn.
- **Region names:** NUTS 3 regions are provinces, islands or districts, so the labels say "province" where it matters: Barcelona, Rome and Venice mean their provinces, while Paris is the city itself.

**Files:** [`day03_polygons.py`](day03_polygons/day03_polygons.py) does everything, and [`results.csv`](day03_polygons/results.csv) lists all 1,247 regions with their rank, share and group.

---

## Day 4: Clusters

![A third of the land in the EU, Norway and Switzerland is just three empty patches](day04_clusters/day04_clusters.png)

### What it shows

The 2021 census counted nobody in 57% of the land in the EU, Norway and Switzerland, measured in 1 km squares. That empty land is not scattered: most of it joins up into three huge patches, which together cover 33% of all land.

| Patch | Land (km²) | Main countries |
| --- | ---: | --- |
| Nordic | 619,000 | Sweden, Norway, Finland |
| Iberian | 409,000 | Spain, Portugal, France |
| South-east | 408,000 | Romania, Bulgaria, Greece, Hungary, Slovakia |

The Iberian patch covers 72% of Spain and reaches from Portugal into France, so you could cross the peninsula without entering a single square kilometre where anyone lives. The fourth largest patch, in the Alps, is only 75,000 km².

### How it was made

1. **Load the grid:** Eurostat's Census 2021 population grid, version 3, which flags every 1 km square as populated or not, by usual residents.
2. **Join empty squares:** squares with nobody in them form one patch when they share a side.
3. **Measure each patch** by its land area, since coastal squares are only partly land.
4. **Draw the map** from the grid itself, with the three largest patches in blue.

### Limitations

- **Empty is not unused:** it means nobody lives there. The land can still be farmland, forest or mountain.
- **Countries differ:** each national statistics office places residents on the grid in its own way, which partly explains sharp edges at some borders, such as the Pyrenees.
- **Water:** lakes such as the IJsselmeer, and squares that are mostly water, count as water rather than empty land, so they neither join patches nor add to the land total.
- **Joining rule:** counting squares that only touch at a corner makes the patches bigger (the south-east one reaches about 660,000 km²), but the same three stay on top.
- **Residents not on the grid:** censuses could not place about 435,000 residents (0.1%) on a square, mostly in France, Italy, Finland and Bulgaria. Spain and Portugal have none, so the Iberian crossing holds. Every square in the three patches has zero residents.
- **Coverage:** the grid covers the EU, Norway, Switzerland and Liechtenstein, so the UK, Iceland and the Balkans outside the EU are left out. The Canary Islands and other far-off islands are counted but off the map.

**Files:** [`day04_clusters.py`](day04_clusters/day04_clusters.py) does everything, and [`results.csv`](day04_clusters/results.csv) lists the three patches.

---

## Day 5: Senses, Sight

![Spain gets two total eclipses in a row, but Madrid and Barcelona miss both](day05_sight/day05_sight.png)

### What it shows

The total eclipse of 12 August 2026 crossed northern Spain, and the next total eclipse, on 2 August 2027, will cross the far south. Nobody in Spain lives inside both paths. Over land, the two paths never come closer than 300 km.

| Eclipse | People in Spain in the path | Share of Spain's 47.4 million |
| --- | ---: | ---: |
| Total, 12 August 2026 | 13.9 million | 29% |
| Total, 2 August 2027 | 3.2 million | 7% |

The 2026 path covered cities such as A Coruña, Oviedo, Bilbao, Valladolid, Zaragoza, Valencia and Palma, but not Madrid or Barcelona. The 2027 path covers Cádiz, Málaga, Ceuta and Melilla, but not Seville. These match the city lists of Spain's Instituto Geográfico Nacional.

### How it was made

1. **Get the paths:** the northern and southern limits of each eclipse from NASA's eclipse site (Fred Espenak, GSFC), read from its interactive map pages. They list more points than the printed tables, including the end of the 2026 path at sunset over the Balearics.
2. **Count the people:** Eurostat's Census 2021 population grid, the same file as Day 4. A 1 km square counts as inside a path when its centre lies between the two limits.
3. **Measure the gap** between the closest points of the two paths over mainland Spain.
4. **Frame the map** so both ends of the 2026 path run off its edges. The path really ends at sunset just east of the Balearics.
5. **Draw the map:** every populated square in Spain, coloured blue or orange when it sits in a total eclipse path. Portugal is left grey because fewer than 20 of its residents live in either path.

### Limitations

- **Edges:** a square counts by its centre, so totals are rounded to 0.1 million. The path widths match NASA's tables (about 290 km over Spain in 2026, 240 km in 2027).
- **Population is from 2021,** and it counts residents, not the visitors who travelled to see the eclipse.
- **Seeing it:** being in the path is not the same as seeing totality. Clouds, and the low sun in 2026, decide that.
- **Coverage:** the grid covers the EU, so people in Morocco under the 2027 path are not counted.

**Files:** [`day05_sight.py`](day05_sight/day05_sight.py) does everything, and [`results.csv`](day05_sight/results.csv) lists the people in each path.

---

## Day 6: Vintage

![Half of Europe's people live on land Rome once ruled](day06_vintage/day06_vintage.png)

### What it shows

The Roman Empire reached its greatest extent in AD 117. Laying those borders over today's population, 366.9 million of Europe's 715.7 million people (51%) live on land Rome once ruled.

| Country | People in 2025 | Share inside the AD 117 borders |
| --- | ---: | ---: |
| France | 64.2 million | 100% |
| Italy | 57.7 million | 100% |
| Turkey, European part | 10.7 million | 100% |
| Spain | 46.5 million | 96% |
| United Kingdom | 67.4 million | 87% |
| Netherlands | 17.6 million | 47% |
| Germany | 83.2 million | 38% |
| Poland | 39.7 million | 0% |
| Russia, west of 60°E | 110.3 million | 0% |

Spain and Portugal are below 100% only because the Canaries, Madeira and the Azores were never Roman. Every country is in [`results.csv`](day06_vintage/results.csv).

### How it was made

1. **Get the borders:** the Roman Empire's AD 117 extent from the Ancient World Mapping Center, derived from the Barrington Atlas.
2. **Check the borders** against 36 frontier towns. The main frontiers hold: in Britain the border runs from the Tyne to the Solway, so Edinburgh is outside; on the Rhine, Cologne is inside and Düsseldorf's east bank outside; on the German limes, Frankfurt and Stuttgart are inside and Giessen and Nuremberg outside; on the Danube, central Vienna is inside and its north bank outside; and Dacia covers Transylvania and Oltenia.
3. **Fix three problems:** the simplified coastline left out coastal cells and small islands such as the Balearics and Malta, so countries wholly inside the empire count in full. The Dutch frontier follows the Old Rhine through Leiden and Utrecht, so Amsterdam is outside. Buda, the site of the legionary fortress of Aquincum, is inside.
4. **Count the people:** GHS-POP's 2025 estimates at about 1 km, for geographic Europe: the same countries as Day 1, west of 60°E, plus Cyprus and Turkey west of the Bosphorus. A cell counts as inside when its centre lies within the borders.
5. **Check the population:** for the EU, Norway and Switzerland, GHS-POP gives 61.2% inside and Eurostat's Census 2021 grid gives 61.7%.
6. **Check the totals:** for the 33 countries with Eurostat 2025 figures, GHS-POP's total is 98% of the official one, although single countries differ (Norway -17%, Albania +19%). Assuming only 30 million people in Ukraine gives 51.7%.
7. **Draw the map:** people in small blocks, blue inside the empire and grey outside, darker where more people live. Blocks with fewer than 25 people are left out of the drawing, because GHS-POP spreads tiny modelled values over empty land. They still count in the totals. Asian Turkey and Russia east of 60°E are drawn as land without people.

### Limitations

- **Ancient frontiers are approximate.** Places close to the line can fall on the wrong side. Muntenia, around Bucharest, and the Banat, around Timișoara, are outside: Trajan held Muntenia only until Hadrian gave it up in 117 and 118, and the Banat's status is debated. Counting both would give 52.3%.
- **Greatest extent is a single moment.** Rome did not rule all of this land for long. Dacia, in today's Romania, was held for about 170 years.
- **Scope drives the number.** Russia, Belarus and Ukraine add 156 million people, almost all outside the empire. Without them, the share is about 66%.
- **Population:** GHS-POP is a modelled 2025 estimate, projected from census data and spread across built-up areas. It is not a census count and has no single census year. Day 4 needs a real count of empty squares, so it uses Eurostat's Census 2021 grid instead.
- **Who is left out:** Asian Turkey, the Caucasus, western Kazakhstan and Rome's lands in Africa and Asia are not counted.

**Files:** [`day06_vintage.py`](day06_vintage/day06_vintage.py) does everything, and [`results.csv`](day06_vintage/results.csv) lists every country.

---

## Day 7: 10 minute map

![The EU's farthest point from the sea is 660 km inland, in Slovakia](day07_ten_minute/day07_ten_minute.png)

### What it shows

The theme asks for a map made in no more than ten minutes, so this one is a rough sketch: just the coastline, Slovakia and three lines. The point in the EU farthest from any sea lies near Trebišov, in eastern Slovakia. From there, the Adriatic is 662 km away, the Baltic 663 km and the Black Sea 666 km.

### How it was made

1. **Map the sea:** Natural Earth's ocean layer at 1:10 million, which includes the Baltic, the Mediterranean and the Black Sea but not lakes such as the Caspian.
2. **Measure the distance** from every 1 km square of the EU, on Eurostat's Census 2021 grid, to the nearest sea, in EPSG:3035.
3. **Check the farthest point:** measure its true distance to each of the three nearest seas from a projection centred on that point.
4. **Sketch the map:** a simplified coastline with a slight wobble, Slovakia, and three straight lines to the seas.

### Limitations

- **Straight lines:** distances are as the crow flies, not by road.
- **Coastline detail:** at 1:10 million, small bays and lagoons are simplified, which can shift distances by a kilometre or two.
- **The sketch:** the coastline is simplified and small islands are left out of the drawing. The distances use the full coastline.
- **Coverage:** the EU's 27 countries only.

**Files:** [`day07_ten_minute.py`](day07_ten_minute/day07_ten_minute.py) does everything, and [`results.csv`](day07_ten_minute/results.csv) holds the point and the three distances.

---

## Day 8: Utopia

![Only 3% of people in the EU already breathe the air of a cleaner future](day08_utopia/day08_utopia.png)

### What it shows

Air as clean as the World Health Organization recommends already exists in parts of the EU. In 2024, 3% of the EU's residents (13 million people) lived where fine particles (PM2.5) averaged 5 µg/m³ or less over the year, the WHO's guideline. Another 57% lived where they averaged between 5 and 10 µg/m³, within the EU's new limit for 2030, and 40% lived above 10.

| Country | Residents with WHO-level air | Residents within the 2030 limit |
| --- | ---: | ---: |
| Finland | 58% | 100% |
| Estonia | 49% | 100% |
| Sweden | 42% | 100% |
| Portugal | 12% | 91% |
| Spain | 4% | 63% |
| France | 2% | 99% |
| Germany | 0.2% | 95% |
| Italy | 0.3% | 18% |
| Poland | 0% | 3% |

Clean air is mostly where few people live: the north, the mountains and inland Iberia. Every country is in [`by_country.csv`](day08_utopia/by_country.csv).

### How it was made

1. **Get the air:** the European Environment Agency's map of PM2.5 for 2024 (validated data, June 2026), an annual average for every 1 km square. Squares the file marks as missing (-99) are skipped.
2. **Get the residents:** Eurostat's Census 2021 population grid, on the same 1 km squares.
3. **Match them:** each square's residents get that square's PM2.5 value, and EU countries come from Eurostat's NUTS 2021 borders.
4. **Count the residents** in three groups: within WHO's guideline (5 µg/m³), within the EU's 2030 limit (10 µg/m³), and above it.

### Limitations

- **Modelled air:** the EEA combines monitoring stations, a chemical transport model and other data. Values are estimates for each square, not measurements.
- **Different years:** the air is from 2024 and the residents from the 2021 census.
- **Annual averages:** a square within the guideline can still have bad days.
- **Close to the line:** many squares sit near 5 µg/m³, so the share moves with the threshold. Counting squares up to 5.5 µg/m³ gives 4.7%, and up to 4.5 gives 1.7%.
- **Not a compliance check:** the EEA describes these maps as European-scale estimates, not for checking formal compliance with limit values. The 2030 limit is used here only as a reference level.
- **Only fine particles:** clean PM2.5 does not mean clean air in every sense. Other pollutants, such as nitrogen dioxide and ozone, are not mapped.
- **Coverage:** the Canaries, Madeira and the Azores (2.6 million residents) are outside the air map and not counted.

**Files:** [`day08_utopia.py`](day08_utopia/day08_utopia.py) does everything, [`results.csv`](day08_utopia/results.csv) holds the EU shares, and [`by_country.csv`](day08_utopia/by_country.csv) the shares for each country.

---

## Day 9: Urban-rural

![Most of the EU is set to have fewer people in 2050 than it has today](day09_urban_rural/day09_urban_rural.png)

### What it shows

Eurostat's newest regional projections (EUROPOP2025, published in October 2026) expect 72% of the EU's 1,165 NUTS 3 regions to have fewer people in 2050 than in 2025. Those regions cover 70% of the EU's land and are home to 57% of its residents. The EU as a whole loses only 1.5%, from 451.8 to 445.0 million.

Where people live decides which way a region goes:

| Region type | Regions | Change, 2025 to 2050 |
| --- | ---: | ---: |
| Predominantly urban | 261 | +3.8% |
| Intermediate | 517 | −3.5% |
| Predominantly rural | 387 | −8.7% |

Urban regions do better than rural ones in 22 of the 23 countries that have both. Belgium is the exception, with both close to +7%.

By residents in 2025, 25% live in regions set to lose more than 10% of their people, 13% in regions losing 5% to 10%, 35% in regions that change less than 5% either way, 11% in regions gaining 5% to 10%, and 16% in regions gaining more than 10%. Every region of Ireland is projected to grow more than 10%. The steepest falls are in Smolyan in Bulgaria (−44%), Kirde-Eesti in north-east Estonia (−43%) and Dobrich in Bulgaria (−41%). Every region is in [`projection_by_region.csv`](day09_urban_rural/projection_by_region.csv).

### How it was made

1. **Get the projection:** Eurostat's `proj_25rp5`, the baseline projection of the total population on 1 January 2025 and 2050, for every NUTS 3 region.
2. **Get the regions:** Eurostat's NUTS 2024 boundaries, which also carry each region's urban-rural type.
3. **Group the regions** in five bands by their change from 2025 to 2050, and count the residents in each band.
4. **Compare region types:** add up 2025 and 2050 residents of urban, intermediate and rural regions.

The urban-rural type comes from Eurostat's 1 km population grid. Squares outside urban clusters (groups of squares with at least 300 people per km² and 5,000 people in total) count as rural. A region is predominantly rural if more than 50% of its people live in rural squares, intermediate between 20% and 50%, and predominantly urban below 20%, with adjustments for regions with large cities and for very small regions.

### Limitations

- **A projection, not a forecast:** the baseline assumes current trends in births, deaths and migration continue. Eurostat's own tests move the share of shrinking regions from 51% (higher migration) to 85% (lower migration), and to 97% with no migration at all. In every test, most regions shrink.
- **Starting point:** the projection starts from its own estimate for 2025 (451.8 million), slightly above Eurostat's count for 1 January 2025 (450.6 million).
- **Whole regions:** each region gets one colour. A shrinking rural region can hold a growing town, and the urban-rural type describes the region as a whole.
- **Different region sizes:** NUTS 3 regions range from small German districts to large Swedish and Finnish counties, so big, thinly populated regions take up much of the map. The bar shows the same result by residents.
- **Coverage:** the Canaries, Madeira, the Azores and the French overseas regions are counted but not drawn.

**Files:** [`day09_urban_rural.py`](day09_urban_rural/day09_urban_rural.py) does everything, and [`projection_by_region.csv`](day09_urban_rural/projection_by_region.csv) holds every region's type, residents and change.

---

## Day 10: Prompting only

![5 AIs drew Europe from memory. ChatGPT and Claude: 91%. Grok: 56%.](day10_prompting/day10_prompting.png)

There is also an animated version, where each AI draws its Europe in turn: [MP4](day10_prompting/day10_prompting.mp4) or [GIF](day10_prompting/day10_prompting.gif).

### What it shows

Five AI chatbots got the same prompt, each in a new chat with web search off: draw 40 European countries as polygons, from memory. Their outlines were then measured against the real borders.

| AI | Model and setting | Right country | Drawn where the country isn't | Missed | Median miss |
| --- | --- | ---: | ---: | ---: | ---: |
| ChatGPT | GPT-6.1 Sol, highest reasoning | 90.7% | 5.2% | 4.1% | 1.1 km |
| Claude | Opus 5.5, highest effort | 90.6% | 5.1% | 4.3% | 1.0 km |
| Gemini | 3.1 Pro, thinking | 76.4% | 14.5% | 9.1% | 2.9 km |
| Mistral | Medium 3.5, thinking | 75.0% | 11.3% | 13.7% | 4.8 km |
| Grok | 4.7, highest reasoning | 55.5% | 22.4% | 22.1% | 15.7 km |

ChatGPT and Claude are a tie: 0.1 points apart, and both put half their points within about 1 km of the real outline. Their answers are still different: of more than 900 distinct coordinates each, only 52 are identical, mostly well-known border corners. The biggest slips are Mistral's Norway, whose first point sits at 4.9°W, off Scotland, so the country stretches across the North Sea, and Grok's Bulgaria, a thin strip along the Danube with only 12% of it in Bulgaria.

### The prompt

```
From memory, with no search or tools, draw these countries as GeoJSON
polygons: the 27 EU countries, the UK, Iceland, Norway, Switzerland,
the Western Balkans, Ukraine, Belarus and Moldova. Use longitude and
latitude, 15 to 60 points per country, and the properties "name" and
"iso_a2". Reply only with the GeoJSON.
```

### How it was made

1. **Prompting:** the same prompt in five new chats in November 2026, with each lab's top model on a standard paid plan, at its highest thinking setting, with web search off. The answers are saved exactly as they came, in [`answers/`](day10_prompting/answers/).
2. **Scoring:** each AI country is compared with the real one, from Natural Earth, with Crimea as part of Ukraine. Land the AI put inside the right country counts as right, land it put outside counts as drawn where the country isn't, and real land it left out counts as missed. The shares are of all land on either map, between 24.6°W and 45°E and 34°N and 72°N, so far-off islands such as the Canaries count for no one.
3. **Median miss:** how far each point the AI wrote sits from the real outline of its country.
4. **Design:** the chart and the animation are drawn in code. That final design layer is the only step not done by prompting.

### Limitations

- **One run each:** asked again, every model draws a slightly different Europe, so the scores are a snapshot, not a benchmark.
- **Settings:** the model names and settings are the ones each app showed in November 2026. Apps change models often.
- **Scoring by area:** big countries weigh more than small ones, so a wrong Malta barely moves a score.
- **Reference detail:** Natural Earth's 1:10m borders are themselves simplified, so differences of about 1 km, like the one between ChatGPT and Claude, are within the detail of the reference.

**Files:** [`day10_prompting.py`](day10_prompting/day10_prompting.py) scores the answers and draws the chart, [`day10_animation.py`](day10_prompting/day10_animation.py) makes the animation, and [`scores.csv`](day10_prompting/scores.csv) holds the scores.

---

## Day 11: Senses, Sound

![Almost half of people in EU cities live with road noise louder than WHO advises](day11_sound/day11_sound.png)

### What it shows

EU law asks every city of over 100,000 people to map its noise every five years and count how many residents live in each 5 dB band. In the latest round, with data for 2021, 294 EU cities reported every road noise band. Of their 113 million residents, 48% live with road noise of 55 dB or more at home, as an average over day, evening and night (Lden).

The WHO advises keeping road noise under 53 dB Lden. The reported bands start at 55 dB, so the number of people above the WHO's advice is higher than the chart shows.

| Road noise at home (Lden) | Share of residents |
| --- | ---: |
| Under 55 dB | 52.1% |
| 55 to 59 dB | 20.3% |
| 60 to 64 dB | 15.2% |
| 65 to 69 dB | 9.0% |
| 70 to 74 dB | 3.0% |
| 75 dB or more | 0.3% |

In 106 of the 294 cities, most residents live with 55 dB or more. Those cities are blue on the map. Paris has the most people above the line, 5.5 million of its 7.1 million residents (77%), followed by Madrid (1.9 million), Bucharest (1.8 million), Marseille (1.3 million) and Vienna (1.3 million). Every city is in [`road_noise_by_city.csv`](day11_sound/road_noise_by_city.csv).

### How it was made

1. **Get the counts:** the EEA's summary of the noise data countries report under the Environmental Noise Directive, 2022 round, road noise in cities.
2. **Keep complete cities:** 294 of the 405 EU cities reported every band from 55 dB up.
3. **Place the cities:** Eurostat's GISCO geocoder, with hand fixes for the names it got wrong. The locations are saved in [`city_locations.csv`](day11_sound/city_locations.csv).
4. **Colour the cities:** blue when at least half the residents live with 55 dB or more, grey otherwise, and a hollow circle when the city didn't report every band. Circles are sized by residents.

### Limitations

- **55 dB, not 53:** the WHO line is 53 dB, but the bands every country reports start at 55 dB. Reporting the 50 to 54 band is voluntary, and few cities do it.
- **Missing cities:** 111 cities didn't report every band. That includes every city in Bulgaria, Greece, Hungary, Slovakia and Slovenia, 44 of Spain's 63, 19 of Romania's 25 and 15 of France's 49. Budapest, Sofia, Lisbon, Bratislava, Ljubljana, Athens, Barcelona, Lille, Toulouse, Sevilla and Palermo all have no data. Barcelona did map its noise, but the figures weren't in the EEA's data at its November 2024 cutoff. Greek cities come without a population figure, so they're drawn at the smallest size.
- **Modelled, not measured:** the counts come from computer models fed with traffic and building data, not from microphones, and each home counts at its noisiest side.
- **Countries model noise in their own way:** all use the common EU method (CNOSSOS-EU), but its inputs and settings vary. Country shares range from 69% in France to 41% in Germany and 31% in Poland, partly for this reason, so compare cities within the same country. Some values look off, like Torrejón de Ardoz (0.2%) and Gijón (3%), but they're kept as reported.
- **Road noise only:** rail, aircraft and industry noise, also in the EEA's data, aren't added.

**Files:** [`day11_sound.py`](day11_sound/day11_sound.py) does everything, [`road_noise_by_city.csv`](day11_sound/road_noise_by_city.csv) holds every city's residents by noise band, and [`city_locations.csv`](day11_sound/city_locations.csv) holds where each city is.

---

## Day 12: Power

![The Netherlands has the most solar panels per person in the EU](day12_power/day12_power.png)

### What it shows

At the end of 2024, the EU had 307 GW of solar panels, about 681 watts for each resident. The Netherlands had the most per person, 1,373 watts, or about three panels for every resident. Spain had 729 watts per person, about half the Dutch figure. The same panel makes 49% more electricity a year in Spain.

| Country | Watts of solar panels per person | Yearly output of 1 kW of panels |
| --- | ---: | ---: |
| Netherlands | 1,373 | 1,036 kWh |
| Germany | 1,091 | 1,052 kWh |
| Austria | 967 | 1,117 kWh |
| Greece | 851 | 1,448 kWh |
| Spain | 729 | 1,544 kWh |
| Italy | 601 | 1,371 kWh |
| Portugal | 525 | 1,535 kWh |
| Malta | 415 | 1,649 kWh |
| Slovakia | 134 | 1,131 kWh |

By installed capacity, Germany holds 30% of the EU's solar panels, Spain and Italy 12% each, France and the Netherlands 8% each, Poland 7%, and the other 21 countries 24% together. Every country is in [`solar_per_person.csv`](day12_power/solar_per_person.csv).

### How it was made

1. **Get the capacity:** Eurostat's installed solar photovoltaic capacity for each country at the end of 2024.
2. **Divide by residents:** Eurostat's population on 1 January 2025.
3. **Measure the sunshine:** the European Commission's PVGIS tool gives the yearly output of 1 kW of panels at the best angle, with 14% system losses, for every half degree of land. Each country gets the average of the points inside it. Malta and Luxembourg are too small for that, so they get their four nearest points. The grid is saved in [`sun_grid.csv`](day12_power/sun_grid.csv).
4. **Draw it:** the sunshine as a warm background on EU land, and a circle per country sized by watts per person, nudged apart so none overlap.

### Limitations

- **Capacity, not electricity:** the map counts panels, not the power they made. A Spanish panel makes more than a Dutch one, so by electricity generated the gap between the two countries is smaller.
- **Two ways to count:** most countries report the inverter output of their panels. Austria and Finland report the panels' rated power, which reads about 10% to 20% higher, judging by the countries that report both.
- **End of 2024:** this is Eurostat's newest year. Most countries, the Netherlands among them, have added more panels since.
- **Sunshine where the land is:** the sunshine is averaged over each country's land, not over the places where panels actually are.
- **"About three panels":** the note assumes a typical modern panel of about 430 W.

**Files:** [`day12_power.py`](day12_power/day12_power.py) does everything, [`solar_per_person.csv`](day12_power/solar_per_person.csv) holds every country's capacity, residents, watts per person and sunshine, and [`sun_grid.csv`](day12_power/sun_grid.csv) holds the PVGIS grid.

---

## Day 13: Interactions

![The 10 biggest Erasmus flows run between four countries](day13_interactions/day13_interactions.png)

### What it shows

In 2023, about 278,000 Erasmus+ students started a stay of three months or more in another country. The ten biggest flows between two countries all run between Spain, Italy, France and Germany, and together they carry 24% of all the students.

| Home country | Host country | Students |
| --- | --- | ---: |
| Italy | Spain | 12,464 |
| Spain | Italy | 10,143 |
| France | Spain | 7,908 |
| Germany | Spain | 7,694 |
| Germany | France | 5,462 |
| Italy | France | 4,895 |
| France | Germany | 4,776 |
| France | Italy | 4,445 |
| Germany | Italy | 4,128 |
| Italy | Germany | 3,698 |

Spain hosted 46,616 students, 17% of the total and more than any other country. It is the first choice for the students of 18 of the 35 countries that send them. A third of Italy's Erasmus students go to Spain.

![Italy and Spain swap more Erasmus students than any other pair](day13_interactions/day13_flows.png)

The second image shows the same data as a chord diagram, for the eight biggest hosts. Italy and Spain exchange 22,607 students, twice as many as France and Spain (11,097), the next pair. Each ribbon runs from the home country to the host country and takes the host's colour.

### How it was made

1. **Get the flows:** the University of Helsinki's open dataset of Erasmus+ student mobility, built from the European Commission's records. It counts students aged 18 or more on stays of at least 90 days, by home and host region and by year.
2. **Add them up by country** for stays that started in 2023, leaving out the few hundred within one country.
3. **Map the ten biggest flows** as arrows from the home country to the host country, coloured by host and sized by students.
4. **Draw the chord diagram** for the eight biggest hosts, with the other 29 countries grouped together.

### Limitations

- **A close cut:** the 11th flow, the Netherlands to Spain (3,693 students), is only 5 students behind the 10th.
- **Longer stays only:** stays under 90 days, staff and students under 18 are not in the dataset.
- **Erasmus+ only:** students who go abroad outside the programme are not counted. Switzerland is not in the programme, so it only appears as a host.
- **Grouped countries:** in the chord diagram, students moving between two of the 29 smaller countries are left out, to keep the main hosts readable.
- **Close first choices:** in Austria, Hungary and Slovenia, Spain beats the next country by less than 5%.

**Files:** [`day13_interactions.py`](day13_interactions/day13_interactions.py) makes both images. [`top_flows.csv`](day13_interactions/top_flows.csv) holds the ten flows, [`first_choice_by_country.csv`](day13_interactions/first_choice_by_country.csv) each country's main destination, and [`flows_between_hosts.csv`](day13_interactions/flows_between_hosts.csv) the table behind the chord diagram.

---

## Day 14: Borgesian map

![European rivers by the sea they end in](day14_borgesian/day14_borgesian.png)

### What it shows

Borges imagined a map so detailed it became the territory. This one draws no borders and no coastlines, only rivers and streams: about 1.2 million km of them across Europe, each draining at least 50 km². The shape of the continent appears from the water alone, and each river takes the colour of the sea it ends in.

The colours split Europe, from the Atlantic to the Urals, into its great drainage basins. 22% of its land drains into the Black Sea, more than into any other sea:

| Sea | Share of Europe's land area |
| --- | ---: |
| Black Sea | 21.9% |
| Caspian Sea and inland | 18.7% |
| Baltic Sea | 17.8% |
| Arctic Ocean | 12.8% |
| Atlantic Ocean | 12.5% |
| Mediterranean | 9.0% |
| North Sea | 7.4% |

Russia explains most of the top of the table. The Volga alone drains about 1.4 million km² into the Caspian Sea, and the Dnieper and the Don join the Danube in the Black Sea. The divides show up as sharp colour edges: in the Black Forest, rain can end up in either the North Sea, through the Rhine, or the Black Sea, through the Danube. The shares are in [`europe_land_by_sea.csv`](day14_borgesian/europe_land_by_sea.csv).

### How it was made

1. **Get the rivers:** WWF's HydroRIVERS for Europe and the Middle East, which links every stretch to the one downstream and to the outlet of its river system.
2. **Find each river's sea:** the sea or gulf in Natural Earth nearest each river system's mouth, grouped into seven seas. Rivers that end in the Caspian Sea, led by the Volga, share a colour, brown, with rivers that never reach the sea, mostly in the dry steppe north of the Caspian.
3. **Keep European land:** Natural Earth's Europe up to the Urals (60°E), plus Cyprus and Turkey's European part. Only stretches whose middle lies there are drawn and counted.
4. **Add up the land:** each stretch's own catchment, summed by sea.
5. **Draw it:** stretches draining at least 50 km², wider the more land they drain, rendered as an image so that over 240,000 lines stay light.

### Limitations

- **Not every stream is drawn:** only stretches draining at least 50 km² are on the map. The shares use every stretch in HydroRIVERS.
- **Where Europe ends:** the eastern edge follows Natural Earth's countries and the 60°E meridian, a straight line close to the Urals. Rivers on the Asian side of Russia, Kazakhstan, Turkey and the Caucasus are left out.
- **Seas are grouped:** the Kattegat counts as the Baltic, the Skagerrak as the North Sea and the Bay of Biscay as the Atlantic, following Natural Earth's names.
- **Modelled rivers:** HydroRIVERS traces where water flows from a satellite elevation model, about 500 m per pixel. The big rivers match the real ones. Small streams are close to reality but not exact: in very flat land, such as the Dutch polders, they follow the terrain rather than the real ditches and canals, and in dry regions some only flow part of the year.

**Files:** [`day14_borgesian.py`](day14_borgesian/day14_borgesian.py) does everything, and [`europe_land_by_sea.csv`](day14_borgesian/europe_land_by_sea.csv) holds the share of Europe's land that drains into each sea.

---

## Day 15: Inside out

![The EU has more sea than land](day15_inside_out/day15_inside_out.png)

### What it shows

Europe inside out: the land is left blank and the sea becomes the map. Every EU country with a coast has an exclusive economic zone, up to 200 nautical miles (370 km) offshore, where it alone can fish, drill and build wind farms. Added up, the EU's waters cover 6.0 million km², 47% more than its 4.1 million km² of land.

The countries with the most sea for each km² of land:

| Country | Sea for each km² of land |
| --- | ---: |
| Malta | 169 km² |
| Portugal | 19 km² |
| Cyprus | 11 km² |
| Ireland | 6.2 km² |
| Greece | 3.7 km² |
| Denmark | 2.5 km² |

Portugal has the biggest waters in the EU, 1.7 million km², thanks to the Azores and Madeira. That is more than Spain or France, which have about 1.0 million km² each. Austria, Czechia, Hungary, Luxembourg and Slovakia have no coast. All 27 countries are in [`sea_and_land.csv`](day15_inside_out/sea_and_land.csv).

### How it was made

1. **Get the waters:** 34 zones from Marine Regions' exclusive economic zones, version 12, including France's overseas regions. Zones two countries share are counted for the one listed first.
2. **Get the land:** Eurostat's land area for each country in 2024, from the `reg_area3` table, which includes the outermost regions.
3. **Compare them:** each country's waters divided by its land, in four bands.
4. **Draw it:** the waters around Europe in EPSG:3035, and France's overseas regions in boxes at the same scale.

### Limitations

- **Only the EU itself:** the Canaries, the Azores, Madeira and France's five overseas regions are part of the EU and are counted. Greenland, French Polynesia, New Caledonia and the Dutch Caribbean islands belong to EU countries but are outside the EU, so their waters are left out.
- **Disputed borders:** some sea borders are disputed, for instance between Greece, Cyprus and Turkey, and around Mayotte, which the Comoros also claim. The map follows Marine Regions.
- **Claimed or declared:** Marine Regions draws the zone each country can claim. In the Mediterranean, some countries have not declared all of theirs as a full exclusive economic zone.

**Files:** [`day15_inside_out.py`](day15_inside_out/day15_inside_out.py) does everything, and [`sea_and_land.csv`](day15_inside_out/sea_and_land.csv) holds each country's land, waters and the ratio between them.

---

## Day 16: Collaborative map

![More than 8 in 10 EU regions gained people through migration in 2024](day16_collaborative/day16_collaborative.png)

### What it shows

The topic was picked together with friends: where do people move? This map shows where they actually went in 2024. Each of the EU's 1,165 NUTS 3 regions is coloured by its net migration, the people who moved in minus the people who moved out, from abroad or from elsewhere in the same country, as a share of its residents.

85% of regions gained people this way, home to 84% of the EU's residents. In total the EU gained 2.5 million people, which is its net migration from outside the EU, since moves between regions and between EU countries cancel out. Spain and Portugal are almost entirely dark blue, while the losses cluster in eastern Poland, Lithuania, northeast Hungary, parts of Greece and northeast France.

The bars compare the regions of the 27 capitals:

| Capital region | Net migration in 2024, % of residents |
| --- | ---: |
| Lisbon | +2.4% |
| Dublin | +2.0% |
| Valletta (all of Malta) | +1.9% |
| Madrid | +1.5% |
| Nicosia (all of Cyprus) | +1.4% |
| Vilnius | +1.3% |
| Luxembourg (the whole country) | +1.2% |
| Helsinki | +1.1% |
| Vienna | +1.0% |
| Prague | +0.9% |
| Zagreb | +0.9% |
| Sofia | +0.9% |
| Ljubljana | +0.7% |
| Berlin | +0.7% |
| Bratislava | +0.5% |
| Warsaw | +0.5% |
| Budapest | +0.4% |
| Rome | +0.4% |
| Stockholm (the whole county) | +0.3% |
| Copenhagen | +0.3% |
| Tallinn | +0.3% |
| Amsterdam | +0.3% |
| Brussels | +0.1% |
| Athens | 0.0% |
| Riga | 0.0% |
| Bucharest | -0.3% |
| Paris (the city alone) | -1.3% |

Every region is in [`net_migration_by_region.csv`](day16_collaborative/net_migration_by_region.csv).

### How it was made

1. **Get the data:** Eurostat's `demo_r_gind3` table for 2024: the crude rate of net migration plus statistical adjustment, net migration, and residents on 1 January, for every NUTS 3 region.
2. **Get the regions:** GISCO's NUTS 2024 boundaries. All 1,165 EU regions have a value.
3. **Find the capitals:** the region that contains each capital's coordinates.
4. **Draw it:** the rate per 1,000 residents divided by 10, so 10 per 1,000 shows as 1%, in five bands.

### Limitations

- **Statistical adjustment:** Eurostat works out net migration as population change minus births and deaths, so corrections to the population count end up in it. 2024 has no extreme outliers. 2023 has some, from census revisions, which is why this map uses 2024.
- **Asylum reception centres:** some of the biggest values come from towns with reception centres, such as Lesvos (+6.7%) or Suhl (-3.5%). They are real moves, but they follow where asylum seekers are first housed.
- **Different region sizes:** NUTS 3 regions range from cities, such as Paris, to whole counties, such as Stockholm, so the capital regions are not strictly comparable.
- **Off the map:** the Canaries, Madeira, the Azores and France's overseas regions are counted but not drawn.

**Files:** [`day16_collaborative.py`](day16_collaborative/day16_collaborative.py) does everything, and [`net_migration_by_region.csv`](day16_collaborative/net_migration_by_region.csv) holds every region's residents, net migration and rate.

---

## Day 17: Light & dark

![On the shortest day, the sun rises 51 minutes later in Madrid than in Warsaw](day17_light_dark/day17_light_dark.png)

### What it shows

The clock time of sunrise on 21 December 2026, the shortest day of the year, in 52 countries and territories from Iceland to Turkey.

Two things decide when the morning gets light. Latitude sets how long the day is, so the north is darker. The clock sets the hour: a place at the western end of its time zone sees the sun later than one at the eastern end. Spain and France keep Central European Time, the same clock as Poland, so the sun rises at 8:34 in Madrid and at 7:43 in Warsaw, which lies 1,300 km further north.

| City | Sunrise | Sunset |
| --- | ---: | ---: |
| Helsinki | 9:24 | 15:13 |
| Brest | 9:07 | 17:25 |
| Vigo | 9:00 | 18:06 |
| Madrid | 8:34 | 17:51 |
| Berlin | 8:15 | 15:54 |
| Lisbon | 7:51 | 17:18 |
| Warsaw | 7:43 | 15:25 |

Vigo and Lisbon sit almost on the same meridian. Portugal keeps the UK's clock and Spain keeps Germany's, so sunrise in Vigo comes 69 minutes after Lisbon's. Belarus and Turkey stay three hours ahead of UTC all year, which gives Minsk a 9:26 sunrise. North of 67.4°N the sun doesn't rise at all.

### How it was made

1. **Work out the sun:** the equations behind NOAA's solar calculator give the sun's declination and the equation of time for that morning. The sun counts as risen when its top edge clears a flat horizon, 90.833° from overhead, which allows for refraction.
2. **Turn it into clock time:** for every pixel of land, solar noon comes from its longitude, sunrise from its latitude, and the hour from its country's winter clock, typed in by hand in `WINTER_CLOCK`.
3. **Draw it:** half-hour bands from "before 7:30" to "after 10:00", with country borders on top. The bars under the map show sunrise to sunset for seven cities.

### Limitations

- **A flat horizon:** mountains and buildings delay the real sunrise. For the 21 labelled cities with a sunrise, the times are within a minute of the ones from the `astral` Python library, so published tables can differ by a minute.
- **One clock per country:** every coloured country keeps a single time on the area shown. Russia spans several time zones and isn't coloured, and neither are North Africa, the Middle East and the Caucasus.
- **Crimea:** Natural Earth draws it with Russia. The script moves it to Ukraine, on Kyiv's clock, following its status in international law.
- **Sunrise only:** the sky brightens during twilight before the sun appears, for longer in the north.
- **One day:** the latest sunrise of the year comes in early January, a few minutes after these times.

**Files:** [`day17_light_dark.py`](day17_light_dark/day17_light_dark.py) does everything. It needs no data beyond the Natural Earth borders.

---

## Day 18: NULL

![The countries that scored zero points at Eurovision](day18_null/day18_null.png)

### What it shows

NULL, read as "nul points": every song that finished a Eurovision show on zero points. There are 41, from 21 countries, between the first contest in 1956 and the 2026 one.

Norway, Austria and Switzerland did it four times each. Spain, Finland and Germany follow with three. Twenty of the 41 came in the first 15 contests, up to 1970. Each jury had only a few points to hand out then, and four countries finished on zero in the same night every year from 1962 to 1965.

| Times | Countries |
| ---: | --- |
| 4 | Austria, Norway, Switzerland |
| 3 | Finland, Germany, Spain |
| 2 | Belgium, Netherlands, Portugal, Turkey, United Kingdom |
| 1 | Czechia, Iceland, Italy, Lithuania, Luxembourg, Monaco, Romania, San Marino, Sweden, Yugoslavia |

Since 2016 the jury and the public each give a score and the two are added, so a zero in total needs a zero from both. It has happened once in a final: the United Kingdom in 2021. The last two zeros came in the second semi-final of 2023, which the public decided alone: Romania and San Marino.

Every entry is in [`nul_points.csv`](day18_null/nul_points.csv).

### How it was made

1. **Type in the list:** from Wikipedia's "Voting at the Eurovision Song Contest", which lists the zero-point entries up to 2015 and the entries with a zero from the jury or the public since 2016.
2. **Check it:** against Aussievision's lists of nul-point entries, which give the same 38 entries up to 2015, and against the results tables of the 2023 to 2026 contests on Wikipedia.
3. **Draw it:** countries coloured by their number of zeros, and one ball per entry on a timeline, stacked by year, with the country's code inside.

### Limitations

- **What counts:** zero points in total at the end of a show, final or semi-final. Entries with a zero from only the jury or only the public since 2016 are left out, because their total was above zero. That covers the United Kingdom in 2024, 2025 and 2026, for example.
- **Semi-finals count:** Switzerland's fourth zero (2004), Czechia's (2009) and the two of 2023 came in semi-finals. Guinness World Records counts finals only and gives the record to Norway and Austria, with four each.
- **Changing rules:** the scoring system changed several times, so a zero in 1962 and a zero in 2021 aren't equally hard to get. Today's 12-point scale started in 1975.
- **1956:** only the winner of the first contest was announced, so its other scores aren't known.
- **Countries as they are now:** Germany's three zeros were West Germany's until 1990. Yugoslavia no longer exists and isn't painted on the map, and Monaco and San Marino are drawn as dots.
- **A hand-typed list:** the script checks the totals (41 entries, 21 countries, four final zeros for Norway and Austria) but the list itself is typed in.

**Files:** [`day18_null.py`](day18_null/day18_null.py) holds the list and draws everything, and [`nul_points.csv`](day18_null/nul_points.csv) is the list as a table.

---

## Day 19: Smell

![Where the EU's 255 protected cheeses are made](day19_smell/day19_smell.png)

### What it shows

Smell, through cheese. The EU register of protected food names holds 255 cheeses made in EU countries: 197 with a protected designation of origin (PDO), where every step happens in the named area, and 58 with a protected geographical indication (PGI), where at least one step does. Each one is a dot, placed where it is made.

France has 58, Italy 57, Spain 32 and Greece 25. Together that is two thirds of the list. The dots crowd the Alps, the Massif Central and Spain's north coast. Finland, Latvia and Luxembourg have none, and Estonia's only candidate, Sõir, is registered as another kind of dairy product (see Limitations). Belgium has one, Herve, a washed-rind cheese known for its smell.

| Country | Cheeses | PDO | PGI |
| --- | ---: | ---: | ---: |
| France | 58 | 47 | 11 |
| Italy | 57 | 54 | 3 |
| Spain | 32 | 27 | 5 |
| Greece | 25 | 23 | 2 |
| Portugal | 12 | 11 | 1 |
| Germany | 9 | 6 | 3 |
| Slovakia | 9 | 1 | 8 |
| Austria | 7 | 7 | 0 |
| Netherlands | 7 | 4 | 3 |
| Poland | 5 | 3 | 2 |
| Slovenia | 4 | 4 | 0 |
| Croatia | 4 | 2 | 2 |
| Sweden | 4 | 2 | 2 |
| Romania | 4 | 1 | 3 |
| Denmark | 4 | 0 | 4 |
| Czechia | 3 | 0 | 3 |
| Lithuania | 3 | 0 | 3 |
| Cyprus | 2 | 1 | 1 |
| Hungary | 2 | 0 | 2 |
| Belgium | 1 | 1 | 0 |
| Bulgaria | 1 | 1 | 0 |
| Ireland | 1 | 1 | 0 |
| Malta | 1 | 1 | 0 |

Istarski ovčji sir is registered by Croatia and Slovenia together. It counts once, for Croatia, which the register lists first. Every cheese is in [`protected_cheeses.csv`](day19_smell/protected_cheeses.csv).

### How it was made

1. **Get the list:** eAmbrosia, the European Commission's register of geographical indications, through its public API. Kept: registered names under customs code 0406 (cheese and curd) from EU countries.
2. **Place each cheese:** by hand, near the centre of its production area, in [`cheese_places.csv`](day19_smell/cheese_places.csv). The register describes each area in words and has no coordinates.
3. **Check the places:** every dot falls inside its own country. For the 96 cheeses that Wikidata also locates, the hand placement is a median of 30 km away.
4. **Draw it:** dots that overlap are nudged apart, and 31 well-known cheeses are named.

### Limitations

- **Approximate places:** a dot stands for an area that can cover a valley or a whole country. Feta is made across mainland Greece and Lesvos and shows as one dot. Pecorino Romano sits in Sardinia, where most of it is made, although its area also covers Lazio and part of Tuscany.
- **Nudged dots:** in crowded areas such as the Alps, dots are moved so they don't hide each other. Half of them move less than 5 km and the furthest about 40 km, always inside their own country. Two dots in the Cyclades sit on the sea beside islands too small to hold them.
- **What the EU calls a cheese:** the filter is the customs code for cheese, 0406. Nine cheese-like products carry the plain dairy code 04 and are left out: two ricottas, three requeijões and Travia from Portugal, Cancoillotte, Obazda and Sõir. The regulations that registered Cancoillotte, Obazda and Sõir put them in class 1.4, other products of animal origin, not class 1.3, cheeses.
- **Pending names:** seven more cheeses have applied and aren't registered yet, including two from Finland and two from Latvia.
- **Protected names only:** the map counts names in the EU register. Countries with many cheeses and few registrations, such as the Netherlands or Germany, look emptier than their cheese counters.
- **EU countries only:** names registered by non-EU countries, such as the UK's or Switzerland's, are left out.
- **A changing list:** the map uses the register as it stood in November 2026. A fresh download can hold new or cancelled names, and the script stops if it finds a cheese without a place.

**Files:** [`day19_smell.py`](day19_smell/day19_smell.py) does everything, [`cheese_places.csv`](day19_smell/cheese_places.csv) holds the hand-placed coordinates, and [`protected_cheeses.csv`](day19_smell/protected_cheeses.csv) is the result, one row per cheese.

---

## Day 20: Hexagons

![Small hexagons, big crowds: where the EU's people pack in](day20_hexagons/day20_hexagons.png)

### What it shows

The EU cut into hexagons of five sizes, so that none holds more than 250,000 people. The hexagons come from H3, the grid Uber built to split the world into hexagons that nest inside each other.

The rule is simple. Start with big hexagons of about 10,000 km². Whenever one holds more than 250,000 residents, split it into its seven smaller hexagons, and repeat down to the fifth size, about 5 km². Empty country keeps its big hexagons and cities break down into small ones, so the size of a hexagon tells you how crowded the place is.

| Typical size | Hexagons | Share of the hexagons' area | Share of the people |
| ---: | ---: | ---: | ---: |
| 10,286 km² | 268 | 46% | 4% |
| 1,718 km² | 1,647 | 43% | 34% |
| 243 km² | 2,743 | 10% | 36% |
| 34 km² | 1,457 | 0.8% | 19% |
| 5 km² | 541 | 0.04% | 7% |

The two smallest sizes cover 1% of the area and hold 26% of the people. A hexagon around Jokkmokk, in northern Sweden, holds about 20,000 people on 8,646 km². The one over central Paris holds 94,000 on 4.6 km², so the first is about 1,900 times as big.

Every hexagon is in [`hexagons.csv`](day20_hexagons/hexagons.csv), with its H3 code, size, people and area.

### How it was made

1. **Get the population:** Eurostat's 2021 census grid, which gives the residents of every 1 km cell. Cells inside an EU country are kept, 442 million people in all.
2. **Put the cells in hexagons:** each cell goes to the smallest H3 hexagon (resolution 7) that its centre falls in.
3. **Choose each hexagon's size:** from the biggest size (resolution 3) down, a hexagon is kept if it holds 250,000 people or fewer. Otherwise its people are passed down to its seven children.
4. **Draw it:** every hexagon whole, coloured by its size, with the smallest in orange. The hexagons are 72% solid, so the borders of EU countries and the major highways (Natural Earth) show through them.

### Limitations

- **A cap, not equal shares:** H3 hexagons come in fixed sizes, so they can't be stretched to hold the same number of people. Hexagons here hold from 0 to 250,000 people, and half of them hold under 48,000.
- **Whole hexagons:** they are drawn in full, so hexagons on the coast reach over the sea and those on a border reach into the neighbour. The area shares count that sea and foreign land too. Only residents of EU countries are counted.
- **Children don't trace their parent:** the seven children of an H3 hexagon cover almost the same ground as the parent, with a slightly different outline. A big hexagon's count comes from its family tree, so it can differ a little from the people living strictly inside the outline drawn. It is also why hexagons of different sizes leave small gaps and overlaps where they meet.
- **Sizes vary:** H3 hexagons of one size aren't all equal. The biggest size runs from 7,700 to 14,900 km² across the EU, so the legend gives the typical (median) size.
- **Not in the grid:** France's five overseas regions fall outside the census grid's extent, which leaves out about 2 million people. The Canaries, Madeira and the Azores are counted and not drawn.
- **Small cells look like specks:** the smallest hexagons are a few pixels wide at this scale.
- **A big download:** the script fetches a 590 MB file from Eurostat the first time it runs, and keeps only the 12 MB layer it needs.

**Files:** [`day20_hexagons.py`](day20_hexagons/day20_hexagons.py) does everything, and [`hexagons.csv`](day20_hexagons/hexagons.csv) is the result, one row per hexagon. It needs the `h3` package, which this update adds to `requirements.txt`.

---

## Day 21: OpenStreetMap

![Every cycle path that volunteers have mapped in OpenStreetMap](day21_openstreetmap/day21_cycle_paths.png)

### What it shows

Nothing on this map but cycle paths, as volunteers have drawn them in OpenStreetMap: 402,897 km of paths for bicycles. Each pixel darkens with the length of path inside it, so cities and well-mapped countries stand out without any roads or labels.

Germany has the most, 91,462 km. The Netherlands has so many for its size that it turns solid: about 1 km of path for every km² of the country.

| Country | Km of cycle path | Km per 100 km² |
| --- | ---: | ---: |
| Netherlands | 37,923 | 102 |
| Belgium | 12,323 | 40 |
| Denmark | 12,539 | 29 |
| Germany | 91,462 | 26 |
| Luxembourg | 489 | 19 |
| United Kingdom | 34,412 | 14 |

Countries tag their paths in different ways. In the Netherlands, 96% of the length is tagged `highway=cycleway`. In Germany, 85% is a path, footway or similar way tagged `bicycle=designated`. Counting only the first kind would leave Germany with 13,602 km, so both kinds are counted here. Every country is in [`cycle_paths_by_country.csv`](day21_openstreetmap/cycle_paths_by_country.csv), with its length, its area on the map and the ratio between them.

### How it was made

1. **Get the paths:** Overture Maps keeps a copy of OpenStreetMap's roads and paths (release 2026-11-18.0) as Parquet files in a public bucket. DuckDB reads the segments with `class = 'cycleway'`, plus those with class `path`, `footway`, `pedestrian` or `bridleway` that are designated for bicycles. It works in 10° tiles so memory stays low.
2. **Sum them in 1 km cells:** each path is cut into pieces of at most 200 m, and every piece adds its length, measured on the WGS84 ellipsoid, to the cell of the EU's 1 km grid (EPSG:3035) that holds its middle.
3. **Give cells a country:** a cell goes to the Natural Earth country that holds its centre, or, on the coast, to the one within 1.5 km. Crimea counts for Ukraine.
4. **Draw it:** the cells become pixels whose darkness grows with the square root of the length inside them, over plain land and borders. Every number on the chart counts only what the map shows.

### Limitations

- **What volunteers have mapped:** some countries are mapped in more detail than others, so part of the gap between them may come from the mapping.
- **Paths of their own only:** a cycle lane or track recorded as a tag on a road (`cycleway=lane` or `cycleway=track`) isn't counted, and neither is a path where cycling is allowed but not designated (`bicycle=yes`).
- **Country areas:** Natural Earth's country shapes include lakes such as the IJsselmeer, so the ratio is per km² of the country, not strictly of land. Countries cut by the edge of the map, such as Norway, Russia and Turkey, count only the part shown.
- **Small countries left out of the bars:** the bars skip countries under 2,000 km², where a few paths move the ratio a lot. Liechtenstein would come second, with 45 km per 100 km².
- **Paths at sea:** about 4,000 km, 1% of the total, fall in cells that Natural Earth's simple coastline puts more than 1.5 km out to sea. They count in the total and for no country.

**Files:** [`extract_osm.py`](day21_openstreetmap/extract_osm.py) reads the paths from Overture and writes the two 1 km grids, [`cycleways_1km.parquet`](day21_openstreetmap/cycleways_1km.parquet) and [`shared_paths_1km.parquet`](day21_openstreetmap/shared_paths_1km.parquet). [`day21_cycleways.py`](day21_openstreetmap/day21_cycleways.py) draws the map from them and writes [`cycle_paths_by_country.csv`](day21_openstreetmap/cycle_paths_by_country.csv). The extract needs `duckdb` and `pyarrow`, which this update adds to `requirements.txt`.

---

## Day 22: Projections

![Finland looks twice as big as Spain on a flat web map](day22_projections/day22_web_mercator.png)

### What it shows

Flat web maps use Web Mercator. It keeps local shapes, so streets cross at the right angles, but it enlarges areas more the farther they are from the equator: 1.7 times at 40°N, 2.4 times at 50°N, 4 times at 60°N and 8.5 times at 70°N. Finland is drawn 5.4 times too big and Spain 1.7 times, so Finland looks twice as big as Spain. It's a third smaller.

Each country appears twice: its outline as a flat web map draws it, and a solid shape at its true size. The farther north a country is, the more its solid shape shrinks inside the outline. Iceland looks 3.8 times as big as Portugal and is only about 15% bigger.

| Country | True size, km² | Drawn on a flat web map |
| --- | ---: | ---: |
| Turkey | 780,476 | 1.7 times too big |
| Ukraine | 599,018 | 2.3 times too big |
| France | 547,133 | 2.1 times too big |
| Spain | 499,601 | 1.7 times too big |
| Sweden | 445,651 | 4.8 times too big |
| Germany | 357,461 | 2.5 times too big |
| Finland | 333,376 | 5.4 times too big |
| Norway | 324,710 | 5.5 times too big |

Turkey is the biggest country with a solid shape, and web maps draw it smaller than Ukraine, Sweden, Finland or Norway. All 53 countries with a solid shape are in [`true_vs_drawn.csv`](day22_projections/true_vs_drawn.csv).

### How it was made

1. **Countries:** Natural Earth's 1:50m borders, cut to the map (27°W to 59.5°E, 34.5°N to 71.5°N). Åland counts with Finland, northern Cyprus with Cyprus and Crimea with Ukraine.
2. **Two areas for each country:** the true area, measured on the WGS84 ellipsoid, and the area Web Mercator (EPSG:3857) draws. Their ratio is how many times too big the country is drawn.
3. **True-size shapes:** each country is drawn again in a Lambert azimuthal equal-area projection centred on it, at the scale Web Mercator has at the equator, and placed at the centre of its outline.
4. **Checks:** the script stops if the headline or the note no longer matches the data.

### Limitations

- **"Too big" against the equator:** Web Mercator draws sizes right only at the equator, so that's the scale every country is compared with.
- **Countries cut by the edge:** only countries whose main landmass fits on the map get a solid shape. Russia, Kazakhstan, Greenland and North Africa show only as outlines.
- **Parts outside the map:** Svalbard, the Canary Islands, the Azores and Madeira are left out of every number. With the Azores and Madeira and official figures, Iceland is 12% bigger than Portugal.
- **Natural Earth's borders:** they include lakes and a simplified coastline, so areas differ a little from official figures. Finland has 333,376 km² here and 338,455 km² officially.
- **Globes:** web maps that switch to a globe when you zoom out, like Google Maps on a computer, show sizes right.

**Files:** [`day22_projections.py`](day22_projections/day22_projections.py) builds the map and writes [`true_vs_drawn.csv`](day22_projections/true_vs_drawn.csv).

---

## Day 23: Senses: Taste

![Where wine ends and beer begins](day23_taste/day23_wine_beer.png)

### What it shows

Every winery and brewery listed in Overture Maps on this map: 65,653 wineries and 21,801 breweries. Blue means wineries outnumber breweries in that area, amber means breweries do, and the colour fades where there are few of either.

Beer wins in the UK and Ireland, the Low Countries, the Nordics and the Baltics, in Ukraine, Belarus and Russia, and narrowly in Turkey. Wine wins nearly everywhere else, including Germany: it has 7,944 wineries and 2,669 breweries, three for every brewery. Half of them (53%) sit within 15 km of the Rhine or the Mosel, against 12% of its breweries, so wine shows up as a blue strip through amber Germany. Official counts point the same way and further: Germany had 14,150 wine-growing businesses in 2023 ([Deutsches Weininstitut](https://www.deutscheweine.de/fileadmin/DWI/News_Medien/Publikationen/Deutscher_Wein_Statistik/Statistik_2025.pdf)) and 1,415 breweries in 2025 ([Destatis](https://www.destatis.de/DE/Presse/Pressemitteilungen/Zahl-der-Woche/2026/PD26_32_p002.html)).

| Where wine wins most | Wineries | Where beer wins most | Breweries |
| --- | ---: | --- | ---: |
| Hungary (1,354 / 136) | 91% | Norway (42 / 370) | 90% |
| Austria (3,684 / 415) | 90% | Ireland (12 / 103) | 90% |
| Italy (14,975 / 1,975) | 88% | Sweden (122 / 724) | 86% |
| Croatia (634 / 86) | 88% | United Kingdom (732 / 2,727) | 79% |
| Greece (743 / 110) | 87% | Finland (48 / 178) | 79% |

Figures in brackets are wineries / breweries, for countries with at least 100 places. All 56 countries are in [`wineries_breweries_by_country.csv`](day23_taste/wineries_breweries_by_country.csv).

### How it was made

1. **Get the places:** DuckDB reads Overture's places (release 2026-11-18.0) in 10° tiles and keeps those whose main category is `winery` or `brewery`, leaving out places marked permanently closed.
2. **Give each place a country:** the Natural Earth country it stands on, or the nearest one for places in the sea within 1 km of the coast. Crimea counts for Ukraine.
3. **Smooth and colour:** both counts are smoothed with an 8 km Gaussian kernel, and each pixel takes the share of wineries among the two: amber below half, blue above. Pixels with few places fade out.
4. **Checks:** the script stops if the headline, the subtitle or the Rhine and Mosel figure above no longer match the data. That figure uses Natural Earth's rivers.

### Limitations

- **Listings, not registers:** about half the places come from Meta and most of the rest from BrightQuery. Some wine shops and bars are listed as wineries or breweries, and small producers without a listing are missing. Filtering by Overture's confidence score barely moves the shares (Germany stays at 75% wineries), so every place is kept.
- **A winery is not a vineyard:** the map counts businesses, not hectares or litres. A big brewery and a family wine cellar count once each.
- **Countries cut by the map:** Russia, Turkey and others count only the part shown. 811 places stand in the sea, more than 1 km from Natural Earth's coastline, and count in the totals but for no country.

**Files:** [`extract_places.py`](day23_taste/extract_places.py) reads the places from Overture and writes [`wineries_breweries.parquet`](day23_taste/wineries_breweries.parquet). [`day23_taste.py`](day23_taste/day23_taste.py) draws the map from it and writes [`wineries_breweries_by_country.csv`](day23_taste/wineries_breweries_by_country.csv).

---

## Day 24: Network

![Europe drawn only by its power lines](day24_network/day24_power_grid.png)

### What it shows

Every power line and cable of 110 kV or more that OpenStreetMap maps across the map: 886,935 km of them, drawn as light on a dark page. Land and borders aren't drawn, so the grid draws the continent by itself. The brighter and warmer the line, the higher its voltage.

| Voltage | Km on the map |
| --- | ---: |
| 380 kV and more | 186,815 |
| 220 to 330 kV | 195,750 |
| 110 to 200 kV | 504,370 |

The five orange dots on the Pyrenees are the only main lines (220 kV or more) between Spain and France: Arkale–Argia (220 kV) and Hernani–Argia (400 kV) by Irun, Biescas–Pragnères (220 kV), Vic–Baixas (400 kV), and the underground direct-current link Santa Llogaia–Baixas, opened in 2015. They're the five that Red Eléctrica, Spain's grid operator, lists as its high-voltage interconnections with France ([Interconexiones eléctricas](https://www.ree.es/sites/default/files/11_PUBLICACIONES/Documentos/06_Interconexiones_DIGITAL.pdf)). Red Eléctrica puts the exchange capacity with France at about 3 GW, and Iberia's capacity to trade with the rest of continental Europe at about 2%, against an EU target of 15% by 2030 ([Red Eléctrica](https://www.ree.es/en/ecological-transition/interconnections)).

### How it was made

1. **Get the lines:** DuckDB reads Overture's infrastructure theme (release 2026-11-18.0) in 10° tiles and keeps OpenStreetMap's `power=line` and `power=cable` ways of 110 kV or more, taking the highest voltage when a line carries several.
2. **Measure and slim them:** each line is cut to the map, measured on the WGS84 ellipsoid, then simplified to 30 m so the data file stays small.
3. **Find the crossings:** the ways of 220 kV or more are joined into continuous routes, and a route crosses from Spain to France where it runs at least 1 km on each side of Natural Earth's 1:10m border. The script stops if it doesn't find exactly Red Eléctrica's five, four AC and one DC.
4. **Draw:** each voltage class is drawn at four times the size and shrunk for smooth edges, with a soft glow under the lines of 380 kV or more.

### Limitations

- **What volunteers have mapped:** OpenStreetMap's grid is close to complete in most of the EU, but voltages are missing on some lines (those can't be placed in a class and aren't drawn), and how much detail is mapped varies between countries.
- **Routes, not circuits:** a pylon line carrying two circuits counts once.
- **A smaller sixth line:** a 150 kV line also crosses from Spain to France in the Val d'Aran. It's below the 220 kV that Red Eléctrica counts as its main interconnections.
- **Cut by the map:** lines outside the map, such as in eastern Russia or North Africa beyond its edge, aren't counted.

**Files:** [`extract_grid.py`](day24_network/extract_grid.py) reads the lines from Overture and writes [`power_lines.parquet`](day24_network/power_lines.parquet). [`day24_network.py`](day24_network/day24_network.py) draws the map from it and writes [`power_lines_km_by_voltage.csv`](day24_network/power_lines_km_by_voltage.csv).

---

## Day 25: Is this a map?

![Europe's population in 132 lines](day25_is_this_a_map/day25_ridgelines.png)

### What it shows

Europe's 712 million people, drawn only as lines. Each line is a strip of land 35 km tall, running west to east. It stays flat where nobody lives and rises with the people in each 1 km column of the strip. Lines further south are drawn in front and hide what is behind them. Coastlines and borders aren't drawn: the shape of the continent comes from where people live.

Moscow is the tallest peak, about four times the 100,000 people that the legend's sample peak shows. London, Paris, Istanbul's European side, Madrid and the Ruhr stand out too, and the north of Scandinavia and Russia stays almost flat.

### How it was made

1. **Population:** GHS-POP 2025 from the European Commission's JRC, the same file as Days 1 and 6, cut to Europe as those days define it: west of 60°E, with Cyprus and Turkey west of the Bosphorus.
2. **Onto the EU's grid:** the 30-arcsecond cells are moved onto 1 km squares in EPSG:3035, adding up the people.
3. **Strips:** the squares are added up in strips 35 km tall, so each line holds the people in each 1 km column of its strip, smoothed a little from west to east.
4. **Draw:** every line uses the same vertical scale, from north to south, and each line hides the ones behind it. Lines are drawn only over land in Europe.
5. **Check:** the script stops if the tallest peak isn't Moscow, which the note names.

### Limitations

- **A modelled estimate:** GHS-POP projects census counts to 2025 and spreads them across 1 km cells using built-up areas seen from satellites. It is not a census count.
- **Strips hide detail:** everything within a 35 km strip falls on one line, so two cities at the same longitude and within 35 km of each other share one peak.
- **Off the map:** islands far from the mainland, such as the Canaries, Madeira and the Azores, are left out, about 4 million people.
- **Istanbul:** only its European side is in this Europe.

**Files:** [`day25_ridgelines.py`](day25_is_this_a_map/day25_ridgelines.py) downloads GHS-POP if needed and draws the map.

---

## Day 26: Water

![Rome gets more rain than London, on far fewer days](day26_water/day26_rain.png)

### What it shows

How many days it rains in a year across Europe, from the Atlantic edge of Ireland, Scotland and western Norway, where it rains on more than 170 days, to most of Spain, Greece and Turkey, where it rains on fewer than 80. Bergen gets rain on 212 days a year.

The number of rainy days says little about how much rain falls. Rome gets more rain than London, on far fewer days:

| City | Rain in a year | Days with rain |
| --- | ---: | ---: |
| Genoa | 1,102 mm | 85 |
| Amsterdam | 944 mm | 150 |
| Rome | 741 mm | 80 |
| London | 664 mm | 126 |
| Paris | 628 mm | 114 |

All figures are yearly averages for 2011 to 2024, in [`rain_by_city.csv`](day26_water/rain_by_city.csv).

### How it was made

1. **Rain:** E-OBS 32.0e, the European gridded record of daily rainfall built from weather stations, on a 0.1° grid (about 10 km), from KNMI's public copy on Amazon S3.
2. **Rainy days and totals:** for each cell, the days with at least 1 mm of rain, the usual threshold for a rainy day, and the total rain, in each full year from 2011 to 2024, then averaged. A year counts for a cell only with data on 95% of its days, and a cell needs 12 of the 14 years.
3. **Map:** each pixel of the map takes the class of the cell it falls in, drawn on Natural Earth's land.
4. **Checks:** the script stops if Rome no longer gets more rain than London on fewer days, or if Bergen's count leaves the 200s.

### Limitations

- **A gridded record:** E-OBS spreads station measurements over the grid, so cells far from stations, in mountains or in the east, are less precise. City figures are for the 10 km cell over each city and can differ a little from the airport station figures that are often quoted.
- **No data:** Iceland and the land east of about 45°E aren't in E-OBS, so they're hatched.
- **Licence:** E-OBS is for non-commercial research and education only. We acknowledge the E-OBS dataset and the data providers in the ECA&D project (Cornes, R., G. van der Schrier, E.J.M. van den Besselaar, and P.D. Jones. 2018: An Ensemble Version of the E-OBS Temperature and Precipitation Datasets, J. Geophys. Res. Atmos., 123).

**Files:** [`day26_water.py`](day26_water/day26_water.py) draws the map from [`rain_2011_2024.npz`](day26_water/rain_2011_2024.npz), the averages for each cell. Without that file, it downloads E-OBS (292 MB) and works them out again.

---

## Day 27: New tool

![If GDP drew the map of Europe...](day27_new_tool/day27_economy_by_gdp.png)

### What it shows

40 European countries redrawn by the size of their economies. They share 1,000 squares, and each square is 0.1% of their combined GDP in 2025, about €24.3 billion. Colour shows GDP per person: apricot below the €41K average of the 40, blue above it. The small map in the box shows the same countries by land.

Germany alone produces more than the 29 smallest economies combined, and five countries make 62% of the total:

| Country | GDP, 2025 | Share of the 40 |
| --- | ---: | ---: |
| Germany | €4.53T | 19% |
| U.K. | €3.55T | 15% |
| France | €2.99T | 12% |
| Italy | €2.26T | 9% |
| Spain | €1.69T | 7% |

Ukraine is the largest of the 40 by land, with 10% of it, and gets 8 squares. Luxembourg has the highest GDP per person, €131K.

### How it was made

1. **The new tool:** [popgrid](https://github.com/databites-tech/popgrid), a Python package that redraws a map as a grid of equal squares and gives each region as many squares as its share of a number. Here the number is GDP.
2. **Figures:** GDP and population for 2025 from the IMF's World Economic Outlook, converted from U.S. dollars at the ECB's 2025 average rate of $1.13 per euro. Land area from the World Bank. The snapshots are in [`data.csv`](day27_new_tool/data.csv) and [`imf_2025.csv`](day27_new_tool/imf_2025.csv).
3. **Squares:** each country's share of the combined GDP, rounded to whole squares. popgrid 0.7.1 gave Bosnia no square and North Macedonia one too many, so the script moves that square.
4. **Checks:** the script recomputes all 27 claims on the chart, such as the 62%, the 29 countries and each "Bigger than", and stops if one is no longer true.

This is the same data and grid as [europe-economy-by-gdp](https://github.com/iamjosepferrer/dataviz/tree/main/europe-economy-by-gdp), redrawn in the style of this challenge.

### Limitations

- **Not all of Europe:** Russia and Türkiye are left out, because most of their land lies outside Europe, and so are the microstates, which the IMF doesn't all cover.
- **Too small for a square:** Kosovo (€11B) and Montenegro (€8B) round to no square, so they aren't drawn.
- **Nominal GDP:** amounts are at market exchange rates, so they don't account for prices being lower in some countries. Ireland's and Luxembourg's figures are inflated by multinationals that book profits there.
- **A forecast year:** the IMF's 2025 figures are estimates that it revises.
- **Shapes:** the squares keep each country roughly in place, but not its shape or its neighbours exactly.

**Files:** [`day27_popgrid.py`](day27_new_tool/day27_popgrid.py) builds the grid and draws the chart.

---

## Day 28: Senses: Feeling

![80 million people in Europe now get a month of nights above 20°C](day28_feeling/day28_tropical_nights.png)

### What it shows

How many tropical nights Europe gets in a year: nights when the temperature never drops below 20°C, so a home without air conditioning stays warm until morning. The map shows the average for 2015 to 2024, from none in most of the north to more than 90 a year in Cyprus and parts of Spain.

80 million people now live where there's at least a month of them a year. In 1985 to 1994, 32 million did. Both counts use the population of 2025, so the change comes from the nights alone:

| Tropical nights a year | People, 1985 to 1994 | People, 2015 to 2024 |
| --- | ---: | ---: |
| 10 or more | 99 million | 144 million |
| 30 or more | 32 million | 80 million |
| 60 or more | 9 million | 24 million |

In Barcelona's cell, they went from 26 a year to 75. The figures are in [`people_by_tropical_nights.csv`](day28_feeling/people_by_tropical_nights.csv).

### How it was made

1. **Temperatures:** E-OBS 32.0e daily minimum temperatures on a 0.1° grid (about 10 km), from KNMI's public copy on Amazon S3.
2. **Tropical nights:** for each cell, the days whose minimum stays above 20°C, the standard climate index (TR), in each full year of 1985 to 1994 and of 2015 to 2024, then averaged per decade. A year counts for a cell only with data on 95% of its days, and a decade needs 8 of its 10 years.
3. **People:** GHS-POP 2025 (the same file as Days 1, 6 and 25), added up onto the E-OBS cells. Europe is the same too: west of 60°E, plus Cyprus and Turkey west of the Bosphorus. Land outside it is drawn plain.
4. **Checks:** the script stops if the 32 and 80 million or Barcelona's 26 and 75 no longer match the data.

### Limitations

- **Single cells:** E-OBS is built from weather stations, and the stations behind a cell change over the years, so one cell can rise or fall for reasons other than the weather (Genoa's falls from 31 to 17). Totals for the whole of Europe are much steadier, so the headline uses those.
- **Cities run hotter:** a 10 km cell mixes a city with its surroundings, so it misses part of the city's own heat. Barcelona's Raval station [counted 88 tropical nights in summer 2025 alone](https://www.eldiario.es/catalunya/barcelona-bate-record-noches-torridas-verano-registra-87-dias-20-grados_1_12574345.amp.html).
- **No data:** the land east of about 45°E isn't in E-OBS, so it's hatched. With some islands and coasts, about 14 million people (2%) aren't counted.
- **Licence:** E-OBS is for non-commercial research and education only. We acknowledge the E-OBS dataset and the data providers in the ECA&D project (Cornes, R., G. van der Schrier, E.J.M. van den Besselaar, and P.D. Jones. 2018: An Ensemble Version of the E-OBS Temperature and Precipitation Datasets, J. Geophys. Res. Atmos., 123).

**Files:** [`count_nights.py`](day28_feeling/count_nights.py) downloads E-OBS (two files, 1.9 GB) and writes [`tropical_nights.npz`](day28_feeling/tropical_nights.npz), the averages for each cell. [`day28_feeling.py`](day28_feeling/day28_feeling.py) draws the map from it.

---

## Day 29: Raster

![Europe is 47% trees and only 1% built-up](day29_raster/day29_landcover.png)

### What it shows

What covers Europe's land, read from a satellite map with 10 m pixels. Trees cover 47% of it, fields 24% and grass and pasture 22%. Buildings and roads cover 1.3%.

The bars add, for each kind of land, the country where it covers the biggest share. Only countries with more than 10,000 km² of land count, so tiny states such as Malta (29% built-up) don't top the list on a handful of pixels. Iceland leads two kinds, so there are five countries:

| Kind of land | Europe | Leader | Runner-up |
| --- | ---: | --- | --- |
| Trees | 47% | Finland, 84% | Slovenia, 77% |
| Grass and pasture | 22% | Ireland, 84% | United Kingdom, 60% |
| Fields | 24% | Moldova, 62% | Ukraine, 61% |
| Shrubs, moss, wetland | 4% | Iceland, 21% | Norway, 15% |
| Bare rock, sand, ice | 2% | Iceland, 37% | Norway, 19% |
| Built-up | 1% | Netherlands, 10% | Belgium, 8% |

The shares for all 39 countries in the ranking are in [`land_cover_shares.csv`](day29_raster/land_cover_shares.csv).

### How it was made

1. **Land cover:** ESA WorldCover 2021 v200, which sorts the world's land into 11 classes. Each 3° tile is a cloud-optimised GeoTIFF on Amazon S3 that also holds smaller copies of itself. The script reads the copy with one pixel for every 64 x 64, so a 10 m pixel about every 600 m, for all 296 tiles that touch Europe, the Arctic islands included.
2. **Classes:** grouped into the seven on the map. Trees include mangroves. Shrubs, herbaceous wetland, and moss and lichen go together, and so do bare ground and snow and ice.
3. **Europe and its countries:** Natural Earth 10m borders, with Crimea in Ukraine. Europe is the same as on Days 1, 6, 25 and 28: west of 60°E, plus Cyprus and Turkey west of the Bosphorus. Land outside it is drawn plain.
4. **Shares:** each pixel counts for its area, which shrinks towards the pole. Lakes and rivers are left out, so a share is of dry land.
5. **Map:** each pixel of the image takes the WorldCover pixel nearest its centre, so the colours mix the way the land does.
6. **Checks:** the script stops if any part of Europe has no WorldCover data, or if the leaders or any figure in the title, text or bars no longer match.

### Limitations

- **A sample:** one pixel in 4,096 is enough for shares of whole countries, but they're estimates. Moldova leads Ukraine on fields by less than a point, so full resolution could swap them.
- **Accuracy:** WorldCover's own check puts it right for 76.7% of pixels worldwide.
- **One year:** the map shows 2021 only, so it says nothing about change.
- **Iceland:** it has a bar but sits off the left edge of the map, which keeps the same frame as the other days.

**Files:** [`extract_landcover.py`](day29_raster/extract_landcover.py) reads WorldCover and writes [`worldcover_64.npz`](day29_raster/worldcover_64.npz) (9 MB). [`day29_landcover.py`](day29_raster/day29_landcover.py) draws the map and the bars from it and writes the CSV.

---

## Data sources and licenses

| Dataset | Used for | Where it comes from | License |
| --- | --- | --- | --- |
| [GHS-UCDB R2024A V1.2](https://human-settlement.emergency.copernicus.eu/ghs_ucdb_2024.php) | Urban centres and population (Days 1, 2) | Downloaded from the JRC's open data site | CC BY 4.0 |
| [GHS-POP R2023A](https://human-settlement.emergency.copernicus.eu/download.php) | Europe's total population (Day 1), people by location (Day 6), population ridgelines (Day 25), people with tropical nights (Day 28) | Downloaded from the JRC's open data site | CC BY 4.0 |
| [Natural Earth](https://www.naturalearthdata.com/) | Land, seas and country boundaries (Days 1 to 29) | GitHub mirror of Natural Earth | Public domain |
| [OSRM](https://project-osrm.org/) on [OpenStreetMap](https://www.openstreetmap.org/copyright) | Driving times and routes (Day 2) | OSRM's free demo server | Data: ODbL, © OpenStreetMap contributors |
| [List of busiest ports in Europe](https://en.wikipedia.org/wiki/List_of_busiest_ports_in_Europe) | Top 10 ports and TEU (Day 2) | Wikipedia, read in November 2026 | CC BY-SA |
| [Eurostat](https://ec.europa.eu/eurostat/data/database) `tour_occ_nin3`, `demo_r_pjanaggr3` | Nights spent and residents (Day 3) | Eurostat's statistics API | Free reuse with credit to Eurostat |
| [GISCO NUTS 2024](https://ec.europa.eu/eurostat/web/gisco/geodata/statistical-units/territorial-units-statistics) | Regional boundaries (Days 3, 16), regions and their urban-rural type (Day 9) | Eurostat's GISCO service | © EuroGeographics for the administrative boundaries. Free for non-commercial use |
| [Eurostat Census 2021 population grid](https://ec.europa.eu/eurostat/web/gisco/geodata/population-distribution/population-grids) | 1 km population grid (Days 4, 5, 7, 8, 20) | Eurostat's GISCO service | © European Union, free reuse with credit |
| [NASA eclipse paths](https://eclipse.gsfc.nasa.gov/solar.html) | Paths of the 2026 and 2027 total eclipses (Day 5) | NASA's eclipse site, by Fred Espenak (GSFC) | Free to use with credit to NASA |
| [AWMC geodata](https://github.com/AWMC/geodata) | Roman Empire at its greatest extent, AD 117 (Day 6) | GitHub, Ancient World Mapping Center, University of North Carolina | ODbL |
| [EEA interpolated air quality data, PM2.5 2024](https://sdi.eea.europa.eu/catalogue/srv/api/records/c3db03e4-82e9-4a40-acb1-a5bd15f11f8c) | Annual PM2.5 on a 1 km grid (Day 8) | European Environment Agency | CC BY 4.0, © EEA |
| [GISCO NUTS 2021](https://ec.europa.eu/eurostat/web/gisco/geodata/statistical-units/territorial-units-statistics) | EU country borders (Day 8) | Eurostat's GISCO service | © EuroGeographics for the administrative boundaries |
| [Eurostat EUROPOP2025](https://ec.europa.eu/eurostat/databrowser/view/proj_25rp5/default/table) `proj_25rp5` | Population projections by NUTS 3 region, 2025 and 2050 (Day 9) | Eurostat's statistics API | Free reuse with credit to Eurostat |
| Five AI chatbots | Europe drawn from memory (Day 10) | Answers from ChatGPT, Claude, Gemini, Mistral and Grok, in [`day10_prompting/answers/`](day10_prompting/answers/) | Generated for this map |
| [EEA noise exposure data, END 2022 round](https://www.eea.europa.eu/data-and-maps/data/data-on-noise-exposure-7) | Residents of each city by road noise band (Day 11) | European Environment Agency | CC BY 4.0, © EEA |
| [GISCO geocoder](https://gisco-services.ec.europa.eu/api) | City locations (Day 11) | Eurostat's GISCO service, built on OpenStreetMap | Data: ODbL, © OpenStreetMap contributors |
| [Eurostat `nrg_inf_epcrw`](https://ec.europa.eu/eurostat/databrowser/view/nrg_inf_epcrw/default/table) | Solar photovoltaic capacity by country, 2024 (Day 12) | Eurostat's statistics API | Free reuse with credit to Eurostat |
| [Eurostat `demo_pjan`](https://ec.europa.eu/eurostat/databrowser/view/demo_pjan/default/table) | Population on 1 January 2025 (Day 12) | Eurostat's statistics API | Free reuse with credit to Eurostat |
| [PVGIS](https://joint-research-centre.ec.europa.eu/photovoltaic-geographical-information-system-pvgis_en) | Yearly output of 1 kW of solar panels (Day 12) | The European Commission's PVGIS API | Free reuse with credit, © European Union |
| [Erasmus+ student mobility, 2014 to 2023](https://zenodo.org/records/16737523) | Students by home and host country (Day 13) | Zenodo, University of Helsinki, from the European Commission's Erasmus+ data | CC BY 4.0 |
| [HydroRIVERS v1.0](https://www.hydrosheds.org/products/hydrorivers) | Rivers and their drainage areas (Day 14) | WWF HydroSHEDS | Free for scientific, educational and commercial use, with credit |
| [Natural Earth marine areas](https://www.naturalearthdata.com/downloads/10m-physical-vectors/10m-physical-labels/) | Names and shapes of seas (Day 14) | Natural Earth | Public domain |
| [Marine Regions, Maritime Boundaries v12](https://www.marineregions.org/eez.php) | Exclusive economic zones (Day 15) | Flanders Marine Institute's web service | CC BY 4.0 |
| [Eurostat `reg_area3`](https://ec.europa.eu/eurostat/databrowser/view/reg_area3/default/table) | Land area by country, 2024 (Day 15) | Eurostat's statistics API | Free reuse with credit to Eurostat |
| [Eurostat `demo_r_gind3`](https://ec.europa.eu/eurostat/databrowser/view/demo_r_gind3/default/table) | Net migration and residents by NUTS 3 region, 2024 (Day 16) | Eurostat's statistics API | Free reuse with credit to Eurostat |
| [NOAA solar calculator](https://gml.noaa.gov/grad/solcalc/calcdetails.html) | Equations for the sun's position, sunrise and sunset (Day 17) | NOAA Global Monitoring Laboratory | Public domain |
| [Voting at the Eurovision Song Contest](https://en.wikipedia.org/wiki/Voting_at_the_Eurovision_Song_Contest) | Entries that scored zero points, and yearly results (Day 18) | Wikipedia | CC BY-SA 4.0 |
| [Aussievision](https://aussievision.net/post/nul-point-entries-in-the-eurovision-song-contest) | A second list of nul-point entries, used as a check (Day 18) | Aussievision | Facts only, cited |
| [eAmbrosia](https://ec.europa.eu/agriculture/eambrosia/geographical-indications-register/) | Registered cheese names with a protected origin or geography (Day 19) | The register's public API | © European Union, free reuse with credit |
| [H3](https://h3geo.org/) | The hexagon grid (Day 20) | Uber, open source | Apache 2.0 |
| [Overture Maps](https://overturemaps.org/) transportation theme, release 2026-11-18.0, built from [OpenStreetMap](https://www.openstreetmap.org/copyright) | Cycle paths (Day 21) | Overture's public bucket on Amazon S3, read with DuckDB | ODbL, © OpenStreetMap contributors |
| [Overture Maps](https://overturemaps.org/) places theme, release 2026-11-18.0 | Wineries and breweries (Day 23) | Overture's public bucket on Amazon S3, read with DuckDB | CDLA Permissive 2.0 |
| [Natural Earth rivers](https://www.naturalearthdata.com/downloads/10m-physical-vectors/10m-rivers-lake-centerlines/) | Rhine and Mosel (Day 23) | naciscdn.org | Public domain |
| [Overture Maps](https://overturemaps.org/) infrastructure theme, release 2026-11-18.0, built from [OpenStreetMap](https://www.openstreetmap.org/copyright) | Power lines and cables (Day 24) | Overture's public bucket on Amazon S3, read with DuckDB | ODbL, © OpenStreetMap contributors |
| [Red Eléctrica](https://www.ree.es/en/ecological-transition/interconnections) | Spain-France interconnections (Day 24) | Red Eléctrica's website and its Interconexiones eléctricas booklet | Facts quoted with attribution |
| [E-OBS 32.0e](https://surfobs.climate.copernicus.eu/dataaccess/access_eobs.php) | Daily rainfall, 2011 to 2024 (Day 26); daily minimum temperatures, 1985 to 1994 and 2015 to 2024 (Day 28) | KNMI's public copy on Amazon S3 | Non-commercial research and education only, with acknowledgement and citation |
| [IMF World Economic Outlook](https://www.imf.org/en/publications/weo) | GDP and population, 2025 (Day 27) | IMF DataMapper API | Free to use with attribution |
| [European Central Bank](https://data.ecb.europa.eu/data/datasets/EXR/EXR.A.USD.EUR.SP00.A) | Dollar to euro rate, 2025 average (Day 27) | ECB Data Portal | Free to use with attribution |
| [World Bank](https://data.worldbank.org/indicator/AG.LND.TOTL.K2) | Land area by country (Day 27) | World Bank API | CC BY 4.0 |
| [ESA WorldCover 10 m 2021 v200](https://esa-worldcover.org/en) | Land cover (Day 29) | ESA's public bucket on Amazon S3 | CC BY 4.0. © ESA WorldCover project 2021 / Contains modified Copernicus Sentinel data (2021) processed by ESA WorldCover consortium. Zanaga et al. (2022), doi:10.5281/zenodo.7254221 |

**Citations**

- Mari Rivero, I. et al. (2024). GHS-UCDB R2024A, GHS Urban Centre Database 2025. European Commission, JRC. doi: [10.2905/1a338be6-7eaf-480c-9664-3a8ade88cbcd](https://doi.org/10.2905/1a338be6-7eaf-480c-9664-3a8ade88cbcd)
- Schiavina, M., Freire, S., Carioli, A., MacManus, K. (2023). GHS-POP R2023A, GHS population grid multitemporal (1975-2030). European Commission, JRC. doi: [10.2905/2FF68A52-5B5B-4A22-8F40-C41DA8332CFE](https://doi.org/10.2905/2FF68A52-5B5B-4A22-8F40-C41DA8332CFE)
- World Health Organization (2018). Environmental Noise Guidelines for the European Region. WHO Regional Office for Europe. [who.int](https://www.who.int/europe/publications/i/item/9789289053563)
- Väisänen, T., Malekzadeh, M., Inkeröinen, O., Järv, O. (2025). Mobility of Erasmus+ students in Europe: geolocated individual and aggregate mobility flows from 2014 to 2023 (v1.1). Zenodo. doi: [10.5281/zenodo.16737523](https://doi.org/10.5281/zenodo.16737523). Data descriptor in Scientific Data, doi: [10.1038/s41597-025-04789-0](https://doi.org/10.1038/s41597-025-04789-0)
- Lehner, B., Grill, G. (2013). Global river hydrography and network routing: baseline data and new approaches to study the world's large river systems. Hydrological Processes, 27(15), 2171 to 2186. doi: [10.1002/hyp.9740](https://doi.org/10.1002/hyp.9740)
- Flanders Marine Institute (2023). Maritime Boundaries Geodatabase: Maritime Boundaries and Exclusive Economic Zones (200NM), version 12. Available at marineregions.org. doi: [10.14284/628](https://doi.org/10.14284/628)

The maps use the Gabarito, Shantell Sans and JetBrains Mono fonts, all under the SIL Open Font License.

## How to recreate the maps

Follow the setup in the [main README](../README.md), then run:

```bash
python 2026/day01_points/day01_points.py
python 2026/day02_lines/day02_lines.py
python 2026/day03_polygons/day03_polygons.py
python 2026/day04_clusters/day04_clusters.py
python 2026/day05_sight/day05_sight.py
python 2026/day06_vintage/day06_vintage.py
python 2026/day07_ten_minute/day07_ten_minute.py
python 2026/day08_utopia/day08_utopia.py
python 2026/day09_urban_rural/day09_urban_rural.py
python 2026/day10_prompting/day10_prompting.py
python 2026/day11_sound/day11_sound.py
python 2026/day12_power/day12_power.py
python 2026/day13_interactions/day13_interactions.py
python 2026/day14_borgesian/day14_borgesian.py
python 2026/day15_inside_out/day15_inside_out.py
python 2026/day16_collaborative/day16_collaborative.py
python 2026/day17_light_dark/day17_light_dark.py
python 2026/day18_null/day18_null.py
python 2026/day19_smell/day19_smell.py
python 2026/day20_hexagons/day20_hexagons.py
python 2026/day21_openstreetmap/day21_cycleways.py
python 2026/day22_projections/day22_projections.py
python 2026/day23_taste/day23_taste.py
python 2026/day24_network/day24_network.py
python 2026/day25_is_this_a_map/day25_ridgelines.py
python 2026/day26_water/day26_water.py
python 2026/day27_new_tool/day27_popgrid.py
python 2026/day28_feeling/day28_feeling.py
python 2026/day29_raster/day29_landcover.py
```

- **Day 1** takes about a minute and downloads about 50 MB. Recalculating Europe's total with `compute_europe_population.py` is optional and downloads about 475 MB.
- **Day 2** sends about 830 requests to the OSRM demo server the first time, at no more than one per second, so it takes around 25 minutes. Results are saved in `cache/`, so you can stop and resume it. The demo server is for reasonable, non-commercial use, so client work needs its own OSRM instance.
- **Day 4** downloads the 566 MB census grid once, then takes about a minute.
- **Day 5** uses the same census grid as Day 4 and three small NASA pages, and takes about a minute.
- **Day 6** downloads the 461 MB GHS-POP grid once, then takes about a minute.
- **Day 7** uses the same census grid as Day 4 and Natural Earth's ocean layer (10 MB), and takes about a minute.
- **Day 8** uses the same census grid as Day 4 and downloads the EEA's 78 MB air quality map once, then takes about a minute.
- **Day 9** downloads Eurostat's projections and the NUTS 2024 regions (25 MB) once, then takes about ten seconds.
- **Day 10** downloads Natural Earth's 10m countries (5 MB) once and takes about a minute. The animation, `day10_animation.py`, also needs ffmpeg and takes about two minutes.
- **Day 11** downloads the EEA's noise summary (0.6 MB) once and takes about twenty seconds. Delete `city_locations.csv` to geocode the cities again, which sends about 400 requests to GISCO.
- **Day 12** downloads Eurostat's figures once and takes about twenty seconds. Delete `sun_grid.csv` to fetch the sunshine grid from PVGIS again, which sends about 4,500 requests and takes several minutes.
- **Day 13** downloads the Erasmus+ flows (18 MB) once from Zenodo and takes about twenty seconds. It makes two images.
- **Day 14** downloads HydroRIVERS for Europe (68 MB) once and takes about twenty seconds.
- **Day 15** downloads 34 sea zones from Marine Regions (31 MB) once, which takes about a minute.
- **Day 21** draws the map from the two 1 km grids in its folder in a few seconds. To rebuild them from Overture, run `extract_osm.py` first: it takes about 15 minutes and keeps about 300 MB of tiles in `data/`.
- **Day 23** draws the map from `wineries_breweries.parquet` in its folder. To rebuild it from Overture, run `extract_places.py` first: it takes a few minutes.
- **Day 24** draws the map from `power_lines.parquet` in its folder. To rebuild it from Overture, run `extract_grid.py` first: it takes a few minutes.
- **Day 28** draws the map from `tropical_nights.npz` in its folder. To rebuild it, run `count_nights.py` first: it downloads 1.9 GB of E-OBS.
- **Day 29** draws the map from `worldcover_64.npz` in its folder in about fifteen seconds. To rebuild it, run `extract_landcover.py` first: it reads 296 tiles from WorldCover's bucket and takes several minutes.

## License

The code is MIT licensed. The maps are CC BY 4.0. Each dataset keeps the license listed above, and anything derived from OpenStreetMap stays under ODbL.
