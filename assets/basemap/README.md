# Self-hosted base map (1 Dec 2026)

A snapshot of the OpenFreeMap "positron" base map so the county map and Through Time don't depend on tiles.openfreemap.org.
- `tiles/{z}/{x}/{y}.pbf`: OpenFreeMap vector tiles (OpenMapTiles schema, planet build 20261122_124456), zoom 0-14, Greene County plus ~2 km. MapLibre over-zooms z14 to the page maximum (19.5). ~14 MB, 918 tiles.
- `sprites/`, `fonts/` (Noto Sans Regular, Bold, Italic; ranges 0-255, 256-511, 8192-8447).
- `base.js`: the style object (`window.OF_BASE`) and glyph URL (`window.OF_GLYPHS`), built by `_work/basemap/make_base_js.py` on the Mac; tiles fetched with `_work/basemap/fetch_basemap.py` (QGIS).
- Data © OpenMapTiles © OpenStreetMap contributors (ODbL); attribution is in the style source. To refresh: delete `tiles/`, update the planet build in `fetch_basemap.py`, run it, rebuild `base.js`.
