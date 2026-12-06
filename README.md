# Oak Forest, Pennsylvania: research website

Research on Oak Forest and coal-company land ownership in Greene County, Pennsylvania: a county-wide property map ("Who owns Greene County?"), aerial views of the village through time, and the longwall panel mined beneath it in 3D.

Live: https://oakforest.juliangiordano.com/ (also https://julianjgiordano.github.io/oak-forest-map/)

- Chains of title for the 31 village parcels are from deeds read at the Greene County Recorder of Deeds (Julian Giordano). They are partial: earlier owners have not yet been traced.
- Parcel boundaries: Pennsylvania DEP PA_Parcels. Acreage and coal-company classification: Greene County assessment records via Vision Government Solutions (accessed 17–18 Nov 2026) and the Greene County Coal-Company Land Ownership Dataset v5.6.
- Pages: `index.html` (landing page), `map/` (county property map, MapLibre GL JS; data in `map/data/`, built by `build_web_data.py` in the project's Mac folder "Greene County Web Map"), `through-time/`, `beneath/` (Panel 75 in 3D, three.js), `about/`. Shared navigation style in `assets/site.css`.
- `data.js` is generated from the project's QGIS GeoPackage and deed CSVs.

## How the site is built and published

A static site on GitHub Pages: plain HTML, CSS and JavaScript, no build step for the pages themselves. Libraries: MapLibre GL JS 5.24.1 and maplibre-contour 0.1.1 from unpkg (pinned with SRI), three.js r170 in `beneath/vendor/`.

**Branches.** `main` is the live site (protected; Pages builds from it). `drafts` holds unpublished work and is public too. Work goes to `drafts` first; publishing copies chosen files from `drafts` to `main` (never a merge), because `drafts` can hold parts that are not ready.

**Every page** starts its `<head>` with the Content-Security-Policy tag, then `<script src="…/assets/gate.js">` (the password screen). A new page needs both, and any new outside service must be added to the CSP.

**Generated files.**
- `story/index.html` is generated: edit `tools/story_parts/` (and `beneath/index.html`, whose head and scene it reuses), then run `python3 tools/make_story.py .`. Never edit the story page by hand.
- `beneath/data/p75.json`: `tools/build_beneath_data.py`, `build_beneath_extra.py`, `build_beneath_gates.py`, `fix_beneath_roads.py`, `build_beneath_power.py` (the source data live in the project's Mac folder).
- `map/data/`: `build_web_data.py` in the Mac folder "Greene County Web Map".
- `through-time/ghost_buildings.geojson` (drafts): `web_export.py` in the Mac folder "Oak Forest Through Time/ghost_buildings".
- `assets/basemap/`: a stored copy of the OpenFreeMap positron style for Greene County (see its README).
- `data.js`, `data/`: `tools/build_data.py` (village map data and downloads).

**Checking and publishing.**
1. `python3 tools/tests/sitecheck.py <checkout>`: every page at desktop and phone size, password screen, no script errors, no missing files (details at the top of the script).
2. `python3 tools/publish.py --drafts <drafts checkout> --main <main checkout> <files…>`: copies the chosen files, rebuilds the story if needed, runs the check. Then add a `CHANGELOG.md` entry, commit and push `main`, and check the live site.
3. Record the version in `CHANGELOG.md` on both branches.
