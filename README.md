# Oak Forest, Pennsylvania: research website

Research on Oak Forest and coal-company land ownership in Greene County, Pennsylvania: a county-wide property map ("Who owns Greene County?"), aerial views of the village through time, and the longwall panel mined beneath it in 3D.

Live: https://oakforest.juliangiordano.com/ (also https://julianjgiordano.github.io/oak-forest-map/)

- Chains of title for 31 parcels in and around the village (24 in the village, 7 beside it) are from deeds read at the Greene County Recorder of Deeds (Julian Giordano). They are partial: earlier owners have not yet been traced.
- Parcel boundaries: Pennsylvania DEP PA_Parcels. Acreage and coal-company classification: Greene County assessment records via Vision Government Solutions (accessed 17–18 Nov 2026) and the Greene County Coal-Company Land Ownership Dataset v5.6.
- Pages: `index.html` (landing page), `map/` (county property map, MapLibre GL JS; data in `map/data/`, built by `build_web_data.py` in the project's Mac folder "Greene County Web Map"), `through-time/`, `beneath/` (Panel 75 in 3D, three.js), `about/`. Shared navigation style in `assets/site.css`.
- `data.js` is generated from the project's QGIS GeoPackage and deed CSVs.

## How the site is built and published

A static site on GitHub Pages: plain HTML, CSS and JavaScript, no build step for the pages themselves. Libraries and fonts are served from the site itself (since 20 Dec 2026; nothing from unpkg or Google Fonts): MapLibre GL JS 5.24.1 and maplibre-contour 0.1.1 in `assets/vendor/` (from npm, SRI-pinned), Inter and Source Serif 4 in `assets/fonts/` (Fontsource, SIL OFL), three.js r170 in `beneath/vendor/`.

**Branches.** `main` is the live site (protected; Pages builds from it). `drafts` holds unpublished work and is public too. Work goes to `drafts` first; publishing copies chosen files from `drafts` to `main` (never a merge), because `drafts` can hold parts that are not ready.

**Every page** has, in its `<head>`, the `noindex` robots tag, then the Content-Security-Policy tag, then `<script src="…/assets/gate.js">` (the password screen). Until publication the site is not to be findable; on publication day noindex and the password screen come off together (the page check fails on a page with noindex but no password screen). The live site has no noindex yet (Julian, 20 Dec 2026). A new page needs both, and any new outside service must be added to the CSP.

**Generated files.**
- `story/index.html` is generated: edit `tools/story_parts/` (and `beneath/index.html`, whose head and scene it reuses), then run `python3 tools/make_story.py .`. Never edit the story page by hand.
- `beneath/data/p75.json`: `tools/build_beneath_data.py`, `build_beneath_extra.py`, `build_beneath_gates.py`, `fix_beneath_roads.py`, `build_beneath_power.py` (the source data live in the project's Mac folder).
- `map/data/`: `build_web_data.py` in the Mac folder "Greene County Web Map".
- `through-time/ghost_buildings.geojson` (drafts; no page uses it since 22 Dec 2026): `web_export.py` in the Mac folder "Oak Forest Through Time/ghost_buildings".
- `assets/basemap/`: a stored copy of the OpenFreeMap positron style for Greene County (see its README).
- `data.js`, `data/`: `tools/build_data.py` (village map data and downloads).

**Page not found.** `404.html` (20 Dec 2026) is what GitHub Pages shows for a missing address; it sets its own `<base>` so its links work at any depth, on the custom domain and the github.io copy.

**Password screen.** `assets/gate.js`; since 20 Dec 2026 it checks a slow hash (PBKDF2-SHA-256, 600,000 rounds) once `HASH2` is set. Make the hash on your own computer with `python3 tools/make_gate_hash.py` (the password is never typed anywhere else); while `HASH2` is empty the older SHA-256 check (`HASH`) still works.

**Offline cache.** `sw.js` at the root (20 Dec 2026), registered by `assets/gate.js` only after a browser has unlocked the site: pages and `gate.js` come fresh when online (saved copy only offline); the site's other files are served from the saved copy and refreshed in the background. Outside services (Mapbox, OpenFreeMap, terrain) are never stored. Raise `VERSION` in `sw.js` to make browsers drop old copies.

**Checking and publishing.**
1. `python3 tools/tests/sitecheck.py <checkout>`: every page at desktop and phone size, password screen, no script errors, no missing files (details at the top of the script).
2. `python3 tools/publish.py --drafts <drafts checkout> --main <main checkout> <files…>`: copies the chosen files, rebuilds the story if needed, runs the check. Then add a `CHANGELOG.md` entry, commit and push `main`, and check the live site.
3. Record the version in `CHANGELOG.md` on both branches.

**Automatic checks (GitHub Actions, `.github/workflows/sitecheck.yml`).** Every push to `main` or `drafts` runs the page check (screenshots kept 7 days under the run's Artifacts). Every Monday `tools/tests/services_check.py` asks OpenFreeMap, Mapbox (satellite and address search), the AWS terrain tiles and the live site for one file each; GitHub emails the owner if a run fails. Both can also be started by hand from the Actions tab (Run workflow).

## Publication day (making the site findable)

Julian, 20 Dec 2026: nothing findable before publication; very findable after. On the day:
1. Remove the `noindex` robots line **and** the `gate.js` line from every page (both together; the page check enforces it), and the gate line from `tools/make_story.py`'s source page (`beneath/index.html`); rebuild the story. Decide whether `/story/` stays out of search (it had its own noindex while unlinked).
2. Add `robots.txt` (allow all; point to the sitemap), `sitemap.xml` (every public page), a `<link rel="canonical">` on each page (the custom domain, so the github.io copy doesn't compete), and structured data (Article for the story, Dataset for the downloads/methods) where useful.
3. Verify the domain in Google Search Console and Bing Webmaster Tools, submit the sitemap, and request indexing of the main pages.
4. Check the Open Graph previews (title, description, image) on each page with a link-preview tester.
5. **Analytics** (Julian, 20 Dec 2026: Google Analytics, his choice, plus Cloudflare Web Analytics):
   - Google Analytics 4: Julian gives the measurement ID (`G-…`) on the day. Add the gtag snippet to every page's `<head>` (after the CSP tag), with `anonymize_ip` and no advertising features; add `https://www.googletagmanager.com` to `script-src` and `https://*.google-analytics.com https://*.analytics.google.com https://www.googletagmanager.com` to `connect-src` (and `img-src`) in every page's CSP, including the story's source page before rebuilding the story.
   - Cloudflare Web Analytics: add the site in the Cloudflare dashboard (Analytics & Logs → Web Analytics; cookie-free) and its beacon script (`https://static.cloudflareinsights.com/beacon.min.js` with the site token) to every page; add `https://static.cloudflareinsights.com` to `script-src` and `https://cloudflareinsights.com` to `connect-src`.
   - About page: a short privacy line saying what is measured (page views, no names or addresses; Google Analytics sets cookies, Cloudflare's does not) and linking to the privacy contact. Decide whether a cookie notice is needed for Google Analytics.
   - Run the page check (CSP violations show up there) and confirm both dashboards receive a visit.

## Large media on Cloudflare R2 (since 20 Dec 2026)

The drone title video and the drone map images are too big for this repo; they go in the R2 bucket `oak-forest-media` (Julian's Cloudflare account, free plan: 10 GB-month storage, 1M writes and 10M reads a month, no egress fees; a $1 budget alert emails him). Public address: `https://pub-e745be405e6243fc9c7182d3f3fb4e33.r2.dev/<file>` (Cloudflare's rate-limited r2.dev address; a custom domain such as `media.juliangiordano.com` would need the domain's DNS on Cloudflare). CORS allows GET and HEAD with Range from the live domain, the github.io address, the private preview and `localhost`/`127.0.0.1:8792`. Every page's CSP lists the address under `img-src`, `media-src` and `connect-src`. Uploads: dashboard (bucket → Objects → Upload, up to 300 MB a file) or the S3 API; keep the original files on the Mac.

## Map parcels as vector tiles (since 20 Dec 2026)

`/map/` draws the 29,000 parcels from vector tiles (`map/data/parcel_tiles/{z}/{x}/{y}.pbf.json`), loading only the part of the county on screen, and fetches the parcel list (`map/data/parcel_index.json`: owner, acres, extent) only when a search, an address or a link to a parcel needs it.
The county parcels file (`parcels.json`) is **not part of the site**: it stays on Julian's Mac as the source, written by `Greene County Web Map/02_Scripts/build_web_data_vgsi_v3.py` to `1 Our Work/Greene County Web Map/01_Data/web_vgsi3/parcels.json`.
After the source changes, rebuild on the Mac from the web folder: `python3 tools/make_parcel_tiles.py .` (needs tippecanoe; finds the source by itself, or pass its path as a second argument). The page check fails if `map/data/parcels.json` is back in the site, and, when run in the Mac web copy, if the tiles were built from an older source.
The test page `map/tiles.html`, `tools/make_tiles_test.py`, `map/data/parcels.pmtiles` and the PMTiles library were deleted on 20 Dec 2026 with Julian's OK (all in the git history).
