# Change log: Oak Forest project website

Every change is a commit on GitHub (Commits tab). To see or restore an earlier version, open a commit and click "Browse files", or ask Claude to restore it. Milestones are listed here by commit.

## Draft (30 Dec 2026, not yet published): Part two starts on the street and goes down through the rock; the machine, coal, corner and rock redrawn (behind ?look=clean)
- story/, order of Part two with `?look=clean`, thirteen pages: the title over Oak Forest from an oblique angle, the ground solid; Oak Forest Road at eye height, with two people on a porch and a truck going by; down through about 600 ft of rock to the coal (the depth follows the scroll); the miner's view; up to the whole face from straight above, the village a faint mark; the diagram (two pages); the machine from straight above (two pages); from over the coal; the headgate corner; the cut-away from the side; the falling roof.
- On the street, house outlines and places, roads, ground, poles and wires are the site's own data.
- The street redrawn (30 Dec, later the same night) after its real look in 2022: double yellow line and narrow shoulders, open lawns, woods on the slopes, low houses among the tall ones, their siding, trim and porches, letter boxes. By eye, after street-level pictures of May 2023 and October 2013 (looked at only; nothing measured, traced or copied from them). House heights are by eye too. The woods stand where the lidar found crowns; the trees on the lawns, the people and the truck (now going up the road, away from the reader) are drawn or invented. A pale blue sky on the pages above ground.
- The rock on the way down: generalized column of USGS map I-699 (Roen, 1972), read off the printed sheet, good to about 1 ft, general for the quadrangle (`tools/seam/strata_sources.md`).
- Miner's view: moved to the headgate side of the machine, where the conveyor runs past loaded; flat round lamps close under the canopies, light from the lamps; the coal face with its joints, partings and draw slate; the drums cut a curved edge into the coal, with pieces, dust and spray coming off; rounder miners.
- Coal on the conveyor: full from the shearer to the headgate, a thin leftover on the tailgate side, on over the stage loader, through the crusher and onto the belt.
- New shearer, conveyor drive, stage loader and crusher. Our own drawing of the type of machine, not Cumberland's.
- From the diagram to the machine: the camera waits until the diagram has given way to the machine at its true size, then comes down. The falling roof runs a pass every 2 seconds (was 3.5).
- Side view: every bed has its own grain; blocks show edges only once they break loose; rock drawn under the seam too.
- After the last page the old drawing no longer shows for a moment before "A house above".
- Phones: the time-lapse chip is top left, the part name is gone, the corner is closer, the side views wider, the test switch fits.
- New file `tools/story_parts/longwall.js.txt` (put in by `make_story.py`). `?look=current` and no `?look`: as before.

## Draft (29 Dec 2026, evening, not yet published): Part two by the clock (behind ?look=clean)
- story/: with `?look=clean` (a trailing slash is now ignored) Part two runs by a clock of its own: the machine works whether or not the reader scrolls, and scrolling only moves the camera. Eleven pages: the title over Oak Forest seen from straight above; the ground turns see-through and the village stays as a faint mark over the panel; the diagram at the face (two pages); the machine from straight above (two pages); the conveyor; the headgate corner with the turn; a new miner's view from the walkway; the cut-away from the side; the falling roof.
- Camera: one spring-damped move between pages (place, direction, distance and lens together); between the views from above, the walkway and the side, a short dip to dark with the cut made in the dark.
- Speeds, shown in a chip top right: the diagram runs a day of mining every 15 seconds (pass counter and date in the chip); the close views run in real time (40 ft a minute); the corner runs about 100 times real speed until the machine is near, then about 8 times while it turns; the cut-away waits the same way, then real time; the falling roof one pass every 3.5 seconds.
- The turn at the end of the face (new): the shearer arrives, backs away about 170 ft along the bend in the conveyor cutting a wedge into the next slice, the end of the conveyor is pushed over, the shearer cuts back into the corner and sets off. After the usual way of cutting in both directions (Mining Monthly / American Longwall Magazine, 2005); distances and stops are assumed. With it a pass takes about 44 minutes, not 35.
- The coal: in the diagram the coal still to be mined and the solid coal around the panel are near-black with faint cleat lines, the mined ground pale; in the 3D views from above the coal has a solid black top (see-through near the face in the tilted views); in the miner's view the coal face is a black wall. Label "Caved rock" reads "Mined: the roof has caved in".
- Wording (all looks): "About 600 feet below it" and "Six hundred feet down" (were 700; the model has 600 to 610 ft of ground over the coal under the village).
- `?look=current` and no `?look`: the old eight pages, unchanged apart from that wording.

## Draft (29 Dec 2026, not yet published): Part two from above, in motion (behind ?look=clean)
- story/: with `?look=clean`, Part two has its own list of steps; with `?look=current`, or no `?look`, the steps are as before (the test switch reloads the page when it crosses between the two). The title card stays up over the walkway view, in real time. Then, in time-lapse: (1) a diagram of panel 75 from straight above, from over the whole panel in to the face; (2) the diagram held at the face, with a pass counter, about 60 passes over the two cards; (3) down into the model at true size, from straight above, canopies see-through, the shearer cutting; (4) the same view a little further back, where the supports step forward; (5) the camera tips and turns to the view from over the coal, the canopies turning solid; (6) along the face to the headgate corner, crusher and belt; (7) and (8) the cut-away from the side and the falling roof, as before, after a fade. Cards: the existing wording re-ordered, with one new short card at (7).
- The diagram in motion: each web of coal is drawn 58 ft deep so the step in the face shows, so one sweep of the drawn machine stands for about 17 passes; the face is always in its true place along the panel. The card says so.
- The shearer in the diagram is drawn after the model seen from above (body in sections, two ranging arms, two drums with vanes and picks), at the diagram's sizes.
- Caved rock in the views from above: one broken field against the backs of the supports, pieces of mixed size, shape and direction, coarser close behind the supports; fixed to the ground and following the supports. It replaces the old low wedges and lumps in these views only.
- New supports (Clean, Dark, Pale): the canopy tip now stands 18 in from the coal, not 0.3 ft (the supports stand 1.2 ft further back; conveyor and shearer unchanged).
- Still test frames `?look=clean&frame=a1wide | a1 | a2 | a2t` kept.

## Draft (29 Dec 2026, not yet published): views from above, four still frames (behind ?look=clean&frame=); the caved-zone sentence
- story/: `/story/?look=clean&frame=a1wide` (or `a1`, `a2`, `a2t`) opens at the first longwall step and holds one frame, with a switch between the four. No motion. `a1wide` and `a1`: a plan of panel 75 drawn as a diagram, north at the top, over the whole panel and in at the face (not to scale across the face: the supports, the shearer and the step in the face are drawn larger than life; one block stands for seven supports). `a2`: the model from straight above, the canopies drawn as outlines over a light tint. `a2t`: the model from over the coal, looking back at the supports. A first test of the plan to tell Part two from two vantage points. Without `frame` the story is as before.
- about/ and beneath/ (sources line): the caved zone is now given as drawn (22 ft high) with what the research says (roughly 3 to 6 times the mining height in general, NIOSH; less than 23.5 ft measured over a Pittsburgh-seam longwall, U.S. Bureau of Mines RI 9040). It said "2 to 8 times the mining height", a range taken from lecture notes.

## Draft (29 Dec 2026, not yet published): 2 m shields, an 8 ft cut, and the rock above and behind the shields rebuilt (behind ?look=clean)
- Numbers (every look, and /beneath/'s close-up): shields 2 m wide, as at Cumberland since 2002, so about 210 across the face (was 1.75 m, about 240); the close-up cuts 8 ft, the 7 ft of coal and the foot of draw slate (MSHA: average mining height 8 ft, October 2022); the panel in the landscape is drawn 10 x 8 ft too (`seam_ft` 8), so the mining height is the same everywhere, and the coal is still described as about 7 ft thick; conveyor card "about six feet a second" (371 ft a minute). "Face sprags" taken out of the text and no longer drawn: shields for this seam have none.
- story/: `?look=clean` (new, the fourth switch position) draws the new supports and a new section of rock in the page's own flat style. The rock is one column: weak beds fall as slabs when the support steps forward, the limestone above hangs a few feet and breaks off in blocks, the beds above bend and crack, and all of it settles as the fallen rock packs down. Positions follow from the face advance, so it runs the same forward and backward. Sources and assumptions: project notes. `?look=current` and the plain page keep the old section.

## Draft (29 Dec 2026, not yet published): longwall rebuild, stage 1: the roof supports, behind ?look=
- story/: with `?look=dark` or `?look=pale`, every support along the face is a new two-leg shield drawn from its side profile (tapered canopy, rigid base with walking plates, caving shield on two pairs of links that move as a linkage, two-stage legs, control unit, hoses, round lamps). No hinged face plates: shields for this seam have none. Proportions from published cross-sections; our own drawing. `?look=current`, and the page without `?look`, are unchanged.
- beneath/index.html: one more colour name (`under`), not used on that page.

## Draft (29 Dec 2026, not yet published): test look for the longwall cut-away, hidden behind ?look=
- story/: `/story/?look=dark` (or `pale`, `current`) opens at the single-support cut-away with a Current / Dark / Pale switch and a speed reading (frames a second), so the look can be timed on a real phone. Cast shadows, reflected light, a surface for each substance, and rounded shapes for the nearest supports. Without `?look` the story is drawn as before. Landscape and imagery unchanged.
- beneath/index.html: four new shape methods in `Kit` (`rbox`, `turn`, `plate`, `hose`), not used by /beneath/ itself.

## Published as v2.11 (main 34bdb0f, 27 Dec 2026): the two drafts below marked "25 Dec" and "22 Dec ... Through Time photographs lined up", plus one About sentence
- Live now: the realigned 1876 plat, the 13.8-acre village outline, the 15 lined-up aerial years, their captions and About wording, sw.js v6.
- about/ (here and on main): the Through Time paragraph says the property lines are from Greene County's own parcel map (they have been since v2.7; it still named the PA DEP parcel layer).
- Still on drafts only: graphics/static/, graphics/coal-purchases/, the added power lines (beneath/, story, their About sentence), the search-engine line and the R2 address.

## Draft (25 Dec 2026, not yet published): the 1876 plat realigned, and the village outline redrawn on it (13.8 acres)
- through-time/tiles/1876/: the plat placed again as a whole (shift, rotation and scale only, so the drawing keeps its shape), fitted to Main and Water Streets, Pursley Creek, the bridge and today's lot corners. The earlier placement, from five street points, drew the village about 8 percent too large. Now about 1 m across the streets and 5 to 10 m at the creek and the bridge (the bridge was 26 m off, now 5). 64 tiles; 17 tiles at the edge of the earlier, larger placement are removed. No change of color. The earlier tiles stay in the git history.
- map/data/village_outline.json: the village outline follows the realigned plat: 13.8 acres (was 15.1). Same 24 parcels, 22 coal-owned. Drawn in the story opening and on graphics/coal-purchases/.
- about/: "an outline of about 14 acres" (was 15); the 1876 row and the paragraph on lining up the images describe the new placement ("about 163 ft to the inch", was 177).
- through-time/: the 1876 caption describes the new placement.
- sw.js: cache version raised so browsers drop the old tiles and outline.

## Draft (22 Dec 2026, night, not yet published): roads corrected in graphics i and i2
- graphics/static/ (unlinked preview page): the roads were checked against the lined-up 2006, 2009, 2018 and 2022 photographs and redrawn where they were off: Oak Forest Road at the bridge (about 2.3 m), the old and new south bends of Water Street (up to 3.3 and 4 m; the old one ran through a house) and the side road at the south end (about 1 to 2.3 m). The "Church" label moved slightly left. Buildings, counts and wording unchanged. The old bend is the least certain, about 1 m, where a tree and shadow hide it.

## Draft (22 Dec 2026, late evening, not yet published): graphic i, version 2, and the year-by-year animation (i2)
- graphics/static/ (unlinked preview page): graphic i redrawn from the corrected outline positions, now 36 buildings in 2006 (22 houses, a church, 13 outbuildings) and 8 in 2026. The added one is a small outbuilding. The note now says that 12 of the 34 buildings lost were gone before a coal-company purchase, or stood on land with none on record (was "at least six"). Replaces the 35-building version below.
- New graphic i2 below it: the same map for every year from 2006 to 2026, with play, pause and a button for each year. It starts when it scrolls into view, and stays still for readers who ask their device for less motion. Where two photographs are more than a year apart, the year shown is the middle of the gap. No photo is shown.

## Draft (22 Dec 2026, not yet published): Through Time photographs lined up with each other
- through-time/tiles/: 15 of the 17 aerial years re-cut so every photograph sits on one frame, the USGS lidar of 2019 (1939, 1950, 1958, 1967, 1982, 1992, 2006, 2008, 2010, 2013, 2015, 2017, 2019, 2022, 2024). 2009 and 2018 already fitted. Typical leftover error in the village about 0.2 to 0.5 m (1939 about 0.8 m; before, up to 4.4 m). Positions only, no change of color. The earlier tiles stay in the git history.
- through-time/ captions and about/: the new errors and how the photographs were lined up. The 1876 plat is unchanged.
- The "Vanished buildings" layer, its counter and its About section are off: no outlines go on top of the photographs (Julian, 22 Dec). What was lost is shown by story graphics i and i2 instead. The data file through-time/ghost_buildings.geojson stays in the repository, unused.
- sw.js: cache version raised so browsers drop the old tiles.

## Draft (22 Dec 2026, not yet published): story graphic i, Oak Forest before and after the buyouts
- graphics/static/ (unlinked preview page): two outline maps drawn to one scale, 35 buildings in 2006 (22 houses, a church, 12 outbuildings) and 8 in 2026 (3 houses, 5 outbuildings); two stood in both years. Buildings traced from the 2006 aerial photo and checked in drone photos of April to August 2026; no photo is shown. The note says that not every loss followed a coal-company purchase.

## Draft (21 Dec 2026, not yet published): more power lines in the Panel 75 model
- beneath/ and the story: 22 new spans from the 2019 lidar (Hoy Hill Road junction, Hoy Hill Road to the substation, the line running north west of Oak Forest Road), and the village: 24 poles and 24 spans, with thin electric wires at the pole tops and two heavier telephone cables lower down along Oak Forest Road; three transformers and a street light.
- Village lines placed from the PEMA 2022 orthophoto and checked against Google Street View (May 2023, September 2026; no Google imagery used on the site). The wires along Water Street and Maple Run Road are assumed; to be checked against drone photos.
- buildPower3d(): poles without wires no longer stop the page. tools/build_beneath_power.py: equipment and telephone cables. Sources lines on beneath/ and about/.
- sw.js: cache version raised.
- Known flaw: the telephone cables cut the corner of one house block, whose porch the model draws at full roof height.

## Published as v2.10 (main e3a882c, 20 Dec 2026): the draft below (Oak Forest definition), without graphics/coal-purchases/

## Draft (20 Dec 2026): Oak Forest defined from the historical record
- The village is now an outline (15.1 acres) drawn from the 1876 atlas plat and the 1961 USGS map. A parcel counts if at least 10 percent of it is inside, or if a building the 1961 map shows inside the outline stands on it: 24 parcels, 22 owned by coal companies (92 percent), 25 of 44 listed acres (56 percent). It was 26 of 31 parcels, 255 of 474 acres (54 percent), chosen during the deed research.
- index.html, map/, about/, graphics/coal-purchases/: wording and numbers; About explains the definition and gives the old count; purchase waves are now 2007-2011 and 2016-2021 (the 1998-2003 purchases were on parcels beside the village).
- map/ and graphics/coal-purchases/: "Oak Forest village" tag on the 24; "Beside Oak Forest" on the other 7 whose deeds were read (they keep their deed histories). beneath/ and story tooltips the same.
- map/data/village_outline.json: the new outline (story opening, coal-purchases preview).
- data/oak_forest_parcels.geojson, data.js: in_village = the 24; new field deeds_read = the 31. data/oak_forest_village_deeds.csv unchanged.
- sw.js: cache version raised so browsers drop the old data files.

## Draft (20 Dec 2026, not yet published): R2 address in the CSP
- Cloudflare R2 bucket oak-forest-media for the drone title video and drone map images (empty until Julian's exports). Its public address (https://pub-e745be405e6243fc9c7182d3f3fb4e33.r2.dev) added to img-src, connect-src and a new media-src in every page's Content-Security-Policy; story rebuilt. README section "Large media on Cloudflare R2".

## Published as v2.9 (main 1eca973, 20 Dec 2026): the two drafts below (tiles map; no OpenFreeMap)

## Draft (20 Dec 2026, not yet published): /map/ draws parcels from vector tiles (Julian: "I like it!")
- map/index.html is now the tiles version (what map/tiles.html was): parcel shapes come as vector tiles (map/data/parcel_tiles/), only for the part of the county on screen, and the parcel list (map/data/parcel_index.json) loads only when a search, an address or a link to a parcel needs it. First view about 1.1 MB instead of about 2.3 MB; phones no longer parse an 11 MB file. Everything else on the page is unchanged.
- map/data/parcels.json is no longer part of the site. It stays on Julian's Mac as the source (Greene County Web Map/01_Data/web_vgsi3/parcels.json); tools/make_parcel_tiles.py reads it from there.
- map/tiles.html now only points to /map/ (old links keep working); tools/make_tiles_test.py retired.
- Page check: fails if map/data/parcels.json is back in the site or the tiles are missing; checks that /map/ draws parcels from the tiles; in the Mac web copy, that the tiles match the source.
- Deleted with Julian's OK: map/tiles.html, tools/make_tiles_test.py, map/data/parcels.pmtiles, assets/vendor/pmtiles/ (no page used them; all in the git history).
- README: the map tiles section rewritten; analytics (Google Analytics and Cloudflare Web Analytics) added to the "Publication day" checklist.

## Draft (20 Dec 2026, not yet published): no more OpenFreeMap at run time
- Story opening map: state lines, state names and the nine city names now come from story/data/region.json (60 KB; made by tools/make_story_region.py from Natural Earth state lines and label points and the place points in the site's stored base map tiles), and label fonts from assets/basemap/fonts/, instead of OpenFreeMap's live planet tiles. "Washington" is now Washington, Pa. only (the old name filter could also label Washington, D.C.). Story rebuilt.
- map/, through-time/, graphics/coal-purchases/: the OpenFreeMap fallback (used only if the site's own stored base map failed to load) removed.
- tiles.openfreemap.org removed from every page's Content-Security-Policy; the page check now fails if a page links to it; the weekly services check no longer tests OpenFreeMap.

## Draft (20 Dec 2026, not yet published): tiles test page, lighter (Julian: "Sounds good!")
- map/tiles.html loads the parcel list (data/parcel_index.json, 0.65 MB compressed) only when it is needed: a search, an address, a link to a parcel or a "same deed" link. Clicking a parcel on the map uses the tile's own fields. First view about 1.1 MB in all, against about 2.3 MB for map/.
- Parcel tiles rebuilt with half the coordinate detail at zooms 7-14 (tippecanoe -D11; zoom 15 unchanged): about 10% smaller at the county view, no visible difference.
- The page check fails if the tiles are older than map/data/parcels.json (the list records the md5 of the file it was built from).

## Draft (20 Dec 2026, not yet published): two small map fixes (Julian: "I like the pin change and the lighter panels - yes to both!")
- map/index.html: the address-search pin is a 30 × 40 px red pin with a white edge and centre dot (was a small dark teardrop); the 2020s longwall-panel shade is #4f4b45 (was #3f3c37) in the map and the legend, so Oak Forest's panels don't read as black in the Mines view. Built 11 Dec in the Mac's _work/map_fixes_2026-12-11/. map/tiles.html rebuilt to match.

## Draft (20 Dec 2026, not yet published): tiles test page works on the private preview
- map/tiles.html now reads a folder of vector tiles (map/data/parcel_tiles/{z}/{x}/{y}.pbf.json, 2,525 tiles, made by tools/make_parcel_tiles.py) instead of the single parcels.pmtiles file: Cloudflare Pages ignores byte-range requests (it sent the whole file with a 200), so the parcels never drew on the preview. Named .json so GitHub Pages and Cloudflare compress them in transit. The PMTiles library and parcels.pmtiles are no longer used by any page.

## Draft (20 Dec 2026, not yet published): password screen easier on phones
- assets/gate.js: a "Show password" box; the password box no longer lets the phone capitalize, autocorrect or autofill it; a wrong try keeps what was typed (selected) so it can be checked; if the password as typed doesn't match, it is tried once more with phone keyboard changes undone (curly quotes, long dashes, ellipsis, non-breaking and trailing spaces, Unicode form). The stored hash is unchanged.

## Draft (20 Dec 2026, not yet published): map drawn from vector tiles, test page
- map/tiles.html (unlinked): the map with parcel shapes as vector tiles (map/data/parcels.pmtiles) and a separate parcel list for search and details (map/data/parcel_index.json), for comparison with map/ before any switch. Built by tools/make_parcel_tiles.py (needs tippecanoe; run on Julian's Mac) and tools/make_tiles_test.py (from map/index.html). Library: PMTiles 4.5.0 in assets/vendor/pmtiles/.
- Measured: whole-county view 1.0 MB of parcel data instead of 2.1 MB; the 0.65 MB parcel list follows after the map has drawn; a village view adds about 10 KB.
- Page check: local server now answers byte-range requests (tools/tests/serve.py), as GitHub Pages does; map/tiles.html added to the pages checked.

## Draft (20 Dec 2026, not yet published): site infrastructure
- Fonts (Inter, Source Serif 4) and MapLibre GL JS / maplibre-contour are served from the site itself (assets/fonts/, assets/vendor/) instead of Google Fonts and unpkg; the library files are byte-identical (same SRI hashes) and the pages look the same. The Content-Security-Policy no longer allows unpkg.com, fonts.googleapis.com or fonts.gstatic.com.
- Every page carries a noindex robots tag until publication (Julian, 20 Dec: not findable before publishing); it comes off together with the password screen (README, "Publication day"). The story's own noindex is now inherited from Panel 75's head.
- Automatic checks on GitHub (.github/workflows/sitecheck.yml): the page check on every push to main or drafts; a weekly check of OpenFreeMap, Mapbox, the terrain tiles and the live site (tools/tests/services_check.py). The page check also fails on Google Fonts or unpkg links, on a page whose font doesn't load, and on a page with only one of noindex and the password screen; it now covers the graphics preview pages.
- Coal purchases preview page: home-screen icon path fixed.
- Password screen (assets/gate.js), version 2: checks a slow hash (PBKDF2-SHA-256, 600,000 rounds) once HASH2 is set; until then the earlier check still works, so nobody is locked out. tools/make_gate_hash.py makes the hash on Julian's own computer.
- New "page not found" page (404.html) with links to every page; works at any depth and on the github.io copy.
- Password screen: new password set (slow-hash check only; the old check is removed, so every browser is asked once for the new password).
- Offline cache (sw.js): after unlocking, the site's own files are kept in the browser, so repeat visits open faster and pages already seen work without a signal. Pages and the password screen always come fresh when online; Mapbox and other outside tiles are never stored.

## Draft (8 Dec 2026, not yet published): story graphics preview
- New unlinked preview page graphics/static/: five static graphics for the story, in one style (three headline numbers, a highlighted sentence, thin bars on one scale): about one acre in seven owned by coal companies (51,920 acres, 14.1 percent); the ten largest owners (CONSOL / Core 29,019 acres, Iron Senergy 16,368, the Game Commission 16,144; private individuals not named); Game Commission land that came straight from coal companies (1,858 of 16,144 acres, 2003–2018); the share above the operating mines (24.9 percent above their panels, 24.1 inside their permit areas, 8.8 elsewhere); land bought before the coal beneath was mined (565 of 764 parcels, 74 percent; median two years ahead). Dataset v5.8. Not linked from any page.
- Story graphics preview page: two more graphics on measured sinking, 2006–2019, from the April 2006 and November 2019 lidar surveys (feet first, metres in brackets; 95% intervals from the December 2026 validation): k1, the ground across the outer edge of a Cumberland Mine longwall panel (about 5.0 ft lower above the panels, 95% 4.6–5.4; half as deep about 200 ft inside the edge; back to its surroundings 160 to 260 ft outside); k2, all 80 panels finished 2007–2019 by mine (3.8 to 5.4 ft lower; county median 4.4 ft, 4.1–4.6; unmined ground measured the same way 0.4 ft or less). Static SVG, a narrower chart on phones.
- Story graphics preview page: graphic h, the mine map under Oak Forest. h1 steps through Cumberland Mine's subsidence map of the village (sheet 31-4, 96th projection, survey 1 March 2023, shown as Penn State publishes it): Panel 75 (about a quarter-mile wide and 2.1 miles long, mined July 2022 to January 2023), the coal face at the end of November and December 2022, the tunnels along the panel, and the plugged Emerald Mine No. 5 shaft (about 616 feet from the top of its casing to the bottom of the coal); a button switches to the spring 2022 aerial photo. h2 is a still: the panel, tunnels and month-end faces redrawn on that photo. Images in graphics/static/img/ (cut from the existing sheet 31-4 and Through Time tiles; no colour change).
- Coal purchases preview page (drafts only): rest of the county 8.8 percent (was 8.7, a 7 December value; v5.7 by listed acreage).

## v2.7 (8 Dec 2026, live as main 794fc2e)
- Published from this branch: everything in the four entries below (v5.8, v5.7, the county parcel lines and address search, Surface / Mines / Both), except the coal-purchases preview page. Still drafts only: the coal-purchases preview page and the vanished buildings in Through Time.

## Draft (8 Dec 2026, not yet published): dataset v5.8
- About page: 2,360 parcels have had a coal-company owner in their recorded history (was 2,359). A full re-read of the county's records on 8 December found 143 records whose sales history the first collection had missed; adding them changes no acreage total.

## Draft (8 Dec 2026, not yet published): dataset v5.7 and the share above the mines
- County totals (About page, map lede and legend, coal-purchases preview): two county accounts that share a tax number with another account turned out to be separate half interests in one farm (a 2008 deed for 190 acres in Center and Jackson townships), so both are now counted. Coal companies: 51,920.3 acres (was 51,829.9); Iron Senergy and predecessors 16,368.2 (was 16,277.8). Still 14.2 percent of listed acreage and 14.1 percent of the county's land.
- About page, "Above the mines": the listed-acreage share now counts each record in proportion to how much of its parcel lies above the panels, instead of placing the whole record by one point: about a quarter of the surface (25 percent; 24.9 percent by listed acreage, 24.5 percent by drawn area; was 23.4 and 24.5).
- About page, method: the acreage check is described on the county's own parcel map (14.1 percent by every method; it still quoted the range from the earlier state parcel layer).

## Draft (7 Dec 2026, not yet published): the county's own parcel lines, address search, mines you can click
- Map: parcel shapes now come from Greene County's own parcel map (the county's Vision Government Solutions parcel layer, downloaded 7 Dec), linked to the assessment records by parcel number. The Pennsylvania DEP shapes used before sat about 20 m (65 ft) south-west of the streets across the county (NAD27 coordinates labelled as NAD83) and had sliver gaps and slanted lines; the county's lines follow the streets. Coordinates kept to 6 decimals, simplified by 0.5 ft (29,143 shapes). The mining facts in each parcel's panel were recomputed on the new shapes.
- Map, address search: the county's published property addresses are matched first (data/addresses.json: house number and street with the parcel number only; no mailing addresses). The pin stays where Mapbox puts the address; the parcel the county's records give that address opens even if the pin falls outside it; otherwise the parcel under the pin, or the nearest, with a second about-as-close parcel dashed. Example: "136 East High Street" opens parcel 31126.
- Map: the search box sits over the map, top left, with the results dropping down under it. The switch reads Surface · Mines · Both ("Owners" renamed). In Mines, parcels are outlines only (no hover or click); a longwall panel or a mine's area can be hovered and clicked, and clicking opens a mine panel in the side panel (DEP operator and permit, permit acres in Greene County, longwall panels in the county and the years they were finished; a clicked panel is outlined and named). In Both, only parcels can be clicked, and a parcel's panel ends with the same information on the mine beneath it (also in Surface). The mining key shows in Mines and Both only (it was showing in Owners too), and the older-mines row in Mines only. The legend gives each coal group's share of the county's land beside its acres (7.9, 4.4 and 1.8 percent: listed acres over the Census land area, as the 14.1 percent in the lede).
- About page: the property-map paragraph describes the current map; sources list the county parcel layer and the address search; the privacy paragraph says the search keeps the county's property addresses (parcel number only).
- Map (later on 7 Dec): parcel shapes relinked to the records more completely (27 coal-company records, 1,183 listed acres, that showed blank now have their shape; e.g. parcel 116848); parcels no longer simplified one by one (that opened hairline gaps between neighbours, mostly in Waynesburg; parcels.json 2.1 MB gzipped instead of 2.0); no edge smoothing on the parcel fill, which drew light seams where two coloured parcels meet.
- Coal purchases preview page (drafts only): permit-area share on the county's parcel map (23.8 percent, 8.7 percent in the rest of the county; was 23.9 and 8.8).
- Panel 75 in 3D and the story: each house now links to its parcel on the county's parcel map (on the old shapes, about 20 m off, 20 of 54 buildings pointed to the neighbouring lot). The village parcel download (data/oak_forest_parcels.geojson), which Through Time also draws, now has the county's shapes (same 78 parcels and fields).
- About page, "Above the mines": recomputed on the county's parcel map: about a quarter of the surface (23 percent; 23.4 percent by listed acreage, 24.5 percent by drawn area), against 14 percent of the county.

## Draft (7 Dec 2026, not yet published): Owners / Mines / Both
- Map: one three-way switch at the bottom of the map replaces the layer checkboxes. Owners (the map opens here): who owns the surface, no mining layers. Mines: permit areas, longwall panels by decade at full strength and the older mined-out areas, with parcels as faint lines (still clickable). Both: owners and mines together, as v2.6 showed them. A key for the mining layers and a one-line note under the legend say what is shown. /map/#oak-forest/beneath opens the village in the Mines view. Chosen by Julian from six mock-ups (7 Dec).

## v2.6 (6 Dec 2026): a simpler county map with address search
- Map: one search box for an address, an owner or a parcel number. Addresses are found through Mapbox (results inside Greene County only; Mapbox often estimates a house's position along its road); choosing one flies there, drops a pin and opens the parcel under it. Typed addresses are not stored by this site; the About box says so.
- Map: the "Coal purchases over time" player is off the map (now on an unlinked preview page, graphics/coal-purchases/, while it is turned into a story graphic). The Topographic base map and the game-land colours and switch are gone (game lands are not coloured on this map; a Game Commission parcel still says so in its text, including a purchase from a coal company; game lands get their own story graphic later). The dashed Oak Forest outline and the map's own "Oak Forest" label are gone (the base map names the village). Switches: Mine permit areas, Longwall panels (shaded by the decade they were finished, drawn under the ownership colours, with a small key; hover gives panel, mine and year) and Older mined-out areas. An "Oak Forest" button on the map replaces the "Go to" list.
- Map, parcel panel: the mining facts in their own "Beneath this parcel" box (permit area, panels above with years, older mine beneath); the legend and switches fold away while a parcel is open. On phones the search comes right after the title. The About box keeps method, sources, limits and privacy; the findings bullets move to the story.
- The purchases preview page (graphics/coal-purchases/) stays on drafts only. Published as main 60dc9e5 (map/index.html and CHANGELOG only).

## v2.5 (6 Dec 2026): Panel 75's measured sinking, the seam floor and the coal-and-rock column
- Panel 75 in 3D and the story: the ground's sinking over panel 75 is now modelled on the sinking measured between the 2006 PAMAP and 2019 USGS lidar surveys over 20 earlier Cumberland panels (mined 2007–2019): about 4¾ ft over the middle (was 4 ft), half that about 200 ft inside the edges (was 70 ft), fading out 200–300 ft beyond them, with the pillars between panels 74 and 75 sinking about 0.7 ft. Timing after U.S. Bureau of Mines RI 9552 (1995): about 15% as the face passes, about 90% at the centre two weeks later, the rest over the following months (was a small part as the face passed and the rest over about seven months). Panel 75 was mined after both surveys, so its own sinking is not measured. Story: house cards say about 3½ ft at three weeks and about 4 ft after months; the crack and damage timing follows the new trough; the Part 1 contour note. About page: new subsidence section with the method and its limits.
- The coal seam's floor follows a smooth surface fitted through 1,429 Pennsylvania DEP seam-elevation points from the Cumberland Mine map sheets near the panel (typical error about 3 ft; the old surface about 5 ft), showing rolls in the seam of up to about 15 ft. Data: seam_grid in beneath/data/p75.json (tools/seam/fit_seam_grid.py).
- The coal and rock beside the shearer in the close-up follow published descriptions of the Pittsburgh seam at Cumberland and the USGS geologic map of the Oak Forest quadrangle (Roen 1972, I-699): the 7 ft main bench in three benches with thin partings, about a foot of draw slate, roof coal and a rider coal in dark shale, then limestone with claystone from about 15 ft up, the thin Redstone coal at about 41 ft and more limestone above (was siltstone and sandstone). About page: the beds and their sources; tools/seam/strata_sources.md.
- A small shed in Oak Forest (structure 3950 on Cumberland Mine sheet 31-4) added.
- Tools: tools/tests/sitecheck.py (page check, desktop and phone) and tools/publish.py (build main from main plus chosen files); README section on how the site is built. Published as main 54e6ff7.

## v2.4 (6 Dec 2026): power lines from lidar, the story on phones, a stored base map, privacy contact, "Above the mines"
- Panel 75 in 3D and the story: the power lines are now drawn from the USGS 3DEP 2019 lidar instead of OpenStreetMap. The Pursley 138 kV line: a double-circuit tubular steel pole (111 ft) north of the substation, the two dead-end poles (93 and 99 ft) where the circuits split, and the slack spans to the substation gantries. The two distribution lines across the panel: 21 wood poles (about 35 to 46 ft) in the cleared corridor. Each wire hangs between its two measured attachment heights with its measured sag (for example 14 ft over the 750 ft 138 kV span). Pole fittings and the gantries are drawn in a general way.
- Data: power3d in beneath/data/p75.json, built by tools/build_beneath_power.py. About page: the power-line source line.
- The story on portrait phones: in the house chapter a wider lens, a closer camera and trees in front cut away, so the house fills the screen; the picture sits between the readout and the card; a portrait framing for the porch and foundation step; labels wrap; the whole-panel views no longer cut off the west end. Desktop unchanged.
- Map and Through Time: the grey base map now loads from a copy stored on this site (assets/basemap/: OpenFreeMap positron style, Greene County, zoom 0–14, OpenStreetMap data of 22 November 2026) instead of OpenFreeMap's servers, so it keeps working if that service is down. Same look.
- Names and privacy: a contact email for corrections and requests to withhold a name (julian.giordano1@gmail.com), what a withheld name looks like ("Private owner"), and a note that earlier versions stay in the public version history. On the map's About box and the About page.
- About page: new paragraph "Above the mines": above the longwall panels of the five operating mines, coal companies own about a quarter of the surface (24 percent), against 14 percent of the county.
- The county-wide data downloads prepared on 4 Dec are not published (withdrawn 6 Dec; data/greene/ removed).

## v2.3.1 (6 Dec 2026, live): password screen
- Every page now opens with a password box (assets/gate.js, loaded first in each page's head); nothing else loads until the password is entered, and the browser remembers it. Added to this drafts branch too, so draft pages carry it when published. Not encryption: the repository stays public; search-engine settings unchanged.

## Draft (4 Dec 2026, not yet published): vanished buildings in Through Time
- Through Time: new layer "Vanished buildings" (on by default) with a counter: outlines of the 78 buildings on the village and neighbouring farm parcels that stood in an earlier photograph and are gone in the one shown, fading with the years since last seen; the counter gives all buildings, houses and the church, and how many are gone. File through-time/ghost_buildings.geojson (outlines, per-year visibility, per-year offsets onto each photograph, counts; no owner names).
- Outlines from the 2006 PAMAP and 2019 USGS lidar, Cumberland sheet 31-4, the Emerald Mine No. 1 final map and the photographs; each moved onto each year's photograph by that year's measured offset.
- About page: "Vanished buildings" method note under Through Time.

## v2.3 (30 Nov 2026): Through Time in original colors, 1967 and 1982 replaced, 2024 added
- Through Time shows every image in its original colors and tones; nothing is adjusted.
- 1967: now the single USDA photograph APU-7HH-233 (4 October 1967), sharper than the earlier blend of APU-7HH-232 and APU-8HH-13; about 2 m average error.
- 1982: now NHAP frame HAP82_107_0094 in its original color-infrared colors (was another frame shown in black and white); about 2.6 m average error.
- 1939, 1950, 1958: remade from the original scans without the earlier contrast stretch.
- New year 2024: USDA NAIP, summer 2024 (via PASDA), the first aerial view after panel 75 was mined beneath the village. 18 views; the timeline's last labelled year is now 2024.
- 1876: the added street-name labels are removed (the atlas's own lettering remains).
- About and landing page: "1876–2024", "Eighteen views", new source rows.

## v2.2 (28 Nov 2026): Panel 75 story and the realistic close-up
- New page /story/: guided scroll story with text cards over the 3D scene (overview and time-lapse; the longwall at real speed; a composite house above as the face passes and over the months after), then free exploring with four buttons. Built from /beneath/ by tools/make_story.py. Card text is a first draft. The page is reachable at /story/ but not yet linked from the menu or the landing page.
- Panel 75 in 3D (/beneath/): the realistic longwall close-up (v1.9, below) and road ends that now meet where mine map sheet 31-4 shows them meeting.
- About page: a note on coal and rock in the close-up.

## v2.1 (28 Nov 2026): Through Time from 1939
- Four early aerial years added to Through Time, from U.S. Department of Agriculture photographs via Penn Pilot (Pennsylvania Geological Survey and PASDA): 1939 (frame APU-106-8, 25 June 1939), 1950 (APU-4F-41, 2 June 1950), 1958 (APU-3V-134, 27 August 1958) and 1967 (APU-7HH-232 and APU-8HH-13, 4 October 1967). 17 views in all.
- Placed on the map with a camera model that corrects for the hills (3DEP elevation), fitted to hundreds of automatically matched features per photograph against the 1992 orthophoto and the other early years. Average error about 1.6 m (1967), 3 m (1958), 3 to 4 m (1950) and 4 m (1939); each year's caption gives its method and error. Tiles: through-time/tiles/1939, 1950, 1958, 1967 (zoom 14 to 18).
- Labelled years on the timeline are now 1876, 1958, 1992, 2010 and 2022 (evenly spaced, so they don't run together on phones). Intro text on Through Time and the landing page: "aerial photographs from 1939 to 2022".
- The 1876 street names are now point labels at each street's midpoint, turned to the street, with the modern name on a second line (Broad Street's label used to be dropped). Shown from zoom 16 as before.
- Site icon (favicon.svg, favicon.ico, apple-touch-icon.png) linked from every page.
- About page: a row per new year in the Through Time sources table, "Seventeen views", the sentence promising the older photographs removed.
- Not published in this release: the Panel 75 story and the Panel 75 close-up changes (still on this drafts branch).

## v2.0.1 (24 Nov 2026)
- Property map: clicking one of the 298 parcel shapes that have no county record no longer opens an empty panel; the tooltip says there is no county record.

## v2.0 (24 Nov 2026): the property map covers all of Greene County
- /map/ is now "Who owns Greene County?": all 29,117 mapped parcels in the county, opening on the whole county (the village view is at /map/#oak-forest). Replaces the village-only map (v1.0–v1.8.1); the old version stays in this repository's history (commit 0e80dd0, file map/index.html) and can be restored.
- Colours match the county figures: CONSOL / Core and affiliates (blue), Iron Senergy and predecessors (orange), other coal companies including Duquesne Light's Warwick Mine land (mauve); Pennsylvania Game Commission land in green, darker where acquired directly from a coal company; other owners left clear. "Coal, outside village" merged into the company colours; Oak Forest marked by a dashed outline.
- Switches: mine permit areas (active solid, no longer active dashed), longwall panels (one colour), older mined-out areas, game lands. Base maps unchanged (Map / Topographic / Satellite).
- "Coal purchases over time" replaces the "year a coal company bought it" colouring: a slider and play button (1940 to today) colour parcels as the county's sales records show coal companies buying them, with a stacked chart of coal-owned acres by company group.
- Parcel panel: a one- or two-sentence plain-language summary (who bought it, when, from whom, acreage, price and how it is known, 2026-dollar equivalent, later transfers between affiliated companies, what the sellers had paid); facts incl. land use in plain words and mining context (permit area, share above longwall panels and years mined); every recorded sale shown as "from A to B" with a label for how the price is known (stated in the deed, calculated from the transfer tax, county record, one total for N parcels, $0 on file, nominal, between affiliated companies). Oak Forest parcels keep Julian's deed chains.
- Search by owner or parcel number across the county; "Go to" Oak Forest, Waynesburg and the four operating mines.
- Data: map/data/ (parcels.json, sales/s*.json loaded on click, mines, panels, mined-out areas, outlines), built by build_web_data.py in the Mac folder "Greene County Web Map/02_Scripts" from dataset v5.6, the coal-map and underground-mines GeoPackages and the village deed data. Owners' names shown as recorded (setting SHOW_PRIVATE_NAMES in map/index.html).
- Landing page card, navigation labels ("Who owns Greene County") and the About page's property-map section and sources updated; new landing preview image (from Fig. 1 of the county figure series).
- Not changed: Through Time, Panel 75 in 3D (only the navigation label).

## v1.9 (built 23 Nov 2026, published 28 Nov 2026 in v2.2): Panel 75 longwall close-up, more realistic
- Shearer: spiral drums with picks and a cutting ring, ranging arms, haulage units, control boxes, headlights, water sprays, trailing cable in its handler.
- Shields: two-part base with control unit, lamp and hoses; canopy with side shields and stiffeners; face sprag that folds away as the shearer comes and is set again after the shield moves up; caving shield; two lemniscate links; legs (barrel and chrome ram). Shorter base so the advance ram has a web of travel.
- Face conveyor: line pans with ramp plate, spill plate, cable trough and rack; chain and moving flight bars; drives at both ends.
- Coal: thrown from the drums onto the conveyor, carried to the headgate, through the crusher and stageloader and out along the belt.
- Gate roads: headgate crusher, stageloader, belt tailpiece and belt with idlers, monorail with hanging cables and hoses, power centre and pump station, stoppings in the crosscuts, a scoop in the supply entry; standing supports in the tailgate, crushed behind the face.
- Miners: shearer operators, a shield operator, a foreman, headgate and tailgate operators, an electrician, a belt examiner, the scoop driver.
- Section beside the shearer: coal not yet mined and the rock above it (illustrative Pittsburgh-seam column); roof beds hang behind the shields and break off (periodic weighting); caved rock heaps up; higher beds bend down with gaps and cracks. Rock falls behind each shield as it moves up, with dust. Switch: "Rock in section".
- See-through cut-away in the close-up: coal and canopies between the eye and the shearer fade out. Seam floor under the panel and gate roads.
- "Real colours" button (close-up): orange shearer and yellow shields, as in footage of the Cumberland longwall. Default stays in the site's palette.
- Landscape view: the part of panel 75 not yet mined is drawn grey while the timeline plays.
- Close-up built only when first opened, so the page loads as before. Phone layout of the timeline bar wraps.

## v1.8.1 (23 Nov 2026)
- About page: new section "Coal-company land across the county" with the county-wide results (51,829.9 surface acres, 14.2% of listed surface acreage / 14.1% of the county's land; Iron Senergy and predecessors 4.4%), coal-rights figures, sources, procedure, difficult cases, acreage checks and limits, from the Greene County Coal-Company Land Ownership Dataset v5.6.

## v1.8 (23 Nov 2026): landing page, About page, Panel 75 longwall and subsidence
- New landing page at the site root with preview cards for the three projects. The property map moved to /map/ (old links to a parcel, /#4861, are forwarded there). A navigation bar on every page links home, to the three projects and to About.
- New About page (/about/): sources, methods and limits for the property map, Through Time and Panel 75; downloads, citations, research-assistance note, names and corrections.
- Panel 75 in 3D:
  - Gate-road pillars drawn as solid blocks as tall as the panel, so the entries between them read as tunnels.
  - The parts of the Emerald panels (21 Right, 6 Right) that pass beneath the block are always shown; "Neighbouring panels, full extent" shows the rest and adds 73 and 74 to the sequence. (Panel 74 lies just outside the block; its gate road, shared with 75, is drawn.)
  - Shearer close-up at true size: a double-drum ranging shearer on the face conveyor and about 240 two-leg shields 1.75 m wide. Behind the shearer each shield lowers, steps forward one web and resets; the conveyor is pushed over in an S-bend; the roof caves in behind the shields; the coal face steps back where the drums have cut. The camera follows the shearer. Labels name the parts.
  - One pass across the 1,393 ft face takes 30 s by default (about 70× real speed), with 2 min and 7 min settings.
  - Subsidence (modelled, drawn 10×): the ground, trees, houses and roads sink over the mined panel, about 4 ft at the centre, reaching ~200 ft beyond the edges (15° angle of draw), a little as the face passes and the rest over ~7 months. Red contour lines mark 1, 2 and 3 ft of sinking; the ground just behind the moving face pulses while the sequence plays. Switch: "Ground sinking".
  - Broken rock above the mined panel: faint cracks in the caved and fractured zones, appearing as the face advances. Switch: "Broken rock above the panel".

## v1.7.1 (23 Nov 2026): security
- Map libraries pinned to exact versions (MapLibre GL JS 5.24.1, maplibre-contour 0.1.1) with integrity fingerprints (SRI), so a changed or tampered copy on unpkg will not run.
- Content-Security-Policy on all three pages: scripts, styles, fonts and map tiles may load only from this site and the services the maps use (unpkg, Google Fonts, OpenFreeMap, Mapbox, AWS Terrain Tiles); no plugins, no forms.
- To update MapLibre later: change the version in both `<script>`/`<link>` tags and replace the `integrity` values with the new file's sha384 hash.

## v1.7 (23 Nov 2026)
- Panel 75 in 3D: the longwall drawn to scale. The shearer (a dark block, about 45 ft long) runs back and forth across the 1,393 ft face, advancing one 42-inch web per pass (bi-directional cutting, as reported for Cumberland in 2005): about 3,200 passes for panel 75. Its path over the last 14 passes is drawn as a fine zigzag behind it. Timing still follows the month-end face positions on sheet 31-4; the shearer's place along the face is worked out from the face advance.
- New "Shearer" button: flies to the face and plays one pass about every 2 seconds (roughly 1,000 times real speed), with an approximate date and the pass number. The month-by-month play is unchanged (at that speed each pass is far too quick to see).
- Gate roads: the three entries on each side of panel 75, with their pillars and angled crosscuts, measured on the Cumberland Mine subsidence map (96th projection, sheet 31-4) and continued at the same spacing beyond the sheet. Pillars drawn as dark blocks at seam depth; switchable under Layers. Data: beneath/data/p75_gates.json from tools/build_beneath_gates.py.

## v1.6 (23 Nov 2026)
- Panel 75 in 3D: neighbouring panels off by default; with them off, the mining sequence plays panel 75 only (Jul 2022 to Jan 2023), from a new "Before mining began" step. Turning them on restores the 73–75 sequence.
- "From below" view replaced by "From above" (straight down, north up; turned 90° on portrait screens).
- House-to-parcel links switched off for now (code kept; `PARCEL_LINKS` in beneath/index.html).

## v1.5 (23 Nov 2026)
- Panel 75 in 3D: mining over time. A slider and play button step through the month-end positions of the longwall face (Cumberland Mine subsidence map, sheet 31-4): panel 73 (Dec 2020–Feb 2021), 74 (Oct 2021–Apr 2022) and 75 (Jul 2022–Jan 2023, passing under Oak Forest in December 2022). The mined part of each panel and the edge walls grow with the face; the unmined part of panel 75 shows as a dashed outline.
- Neighbouring panels: Cumberland 73 and 74 and Emerald 21 Right and 6 Right (1993) as faint sheets, each on its own quadratic fit to PA DEP seam elevations; switchable under Layers. (Emerald 20 Right left out: no seam points near it.)
- Houses link to their parcels: hover for the parcel number and whether a coal company owns it (no owner names); click opens it on the property map.
- Data: beneath/data/p75_extra.json, made by tools/build_beneath_extra.py.

## v1.4 (23 Nov 2026)
- New page: Panel 75 in 3D (/beneath/). The land above Cumberland Mine longwall panel 75 (mined 2022–23) and the panel at its true depth, seen through the ground, in the style of the "Panel 75 from the south" poster. Rotate 360°, zoom, pan, look from below.
- Panel shown as on the poster (red slab at the seam, drawn 10× its 7 ft height, blended through the land; dotted outline on the ground; corner lines), plus translucent edge walls fading from the slab up to the surface outline, with faint dashed verticals.
- Controls: ground transparency slider; views (from the south, Oak Forest close-up, from below; portrait screens open on an oblique view fitted to the block); true height or 3× vertical exaggeration (trees and buildings not stretched); layer switches; labels hide when they overlap or leave the screen; keyboard controls; text description for screen readers; social preview image from the poster.
- Built with three.js r170 (vendored in beneath/vendor, MIT licence). Data: beneath/data/p75.json + p75.bin (~610 KB), made by tools/build_beneath_data.py from Longwall Posters/01_Data/p75_block_data.json and p75_labels.json.
- Property map links to the new page.

## v1.3 (21 Nov 2026)
- Through Time: added the 1876 county atlas plat of Oak Forest (Caldwell's atlas, p. 124; David Rumsey Map Collection scan) as the earliest view. Georeferenced by a similarity fit (scale, rotation, shift) to five street points from the 1992 orthophoto: RMSE about 4 m; plat drawn at about 177 ft to the inch (printed: 260). Clipped to the Oak Forest panel; tiles z14-19. 1876 street names (Main, Broad, Water, South) shown with modern equivalents when "Place names" is on.

## v1.2.1 (21 Nov 2026)
- Through Time: removed 1904, 1961 and 2004 (not presentable); added 1982 (NHAP, placed by feature matching to 1992, black and white with contrast stretch). Older PennPilot years (1939–1967) not yet placed.

## v1.2 (21 Nov 2026)
- New page: Oak Forest Through Time (/through-time/): 11 views, 1992–2022 (aerial photographs 1992–2022 from USGS, USDA NAIP, PAMAP and PEMA), with timeline/play, swipe and lens modes, optional property lines. Tiles in through-time/tiles/<year> (WebP, ~47 MB), made with GDAL from the files in the Oak Forest folder.
- Property map links to the new page.

## v1.1.1 (21 Nov 2026)
- Custom domain oakforest.juliangiordano.com (CNAME added by Julian in GitHub settings); preview image and citation now use it.

## v1.1 (21 Nov 2026)
- Switched from Mapbox GL JS to MapLibre GL JS. Street map: OpenFreeMap vector tiles (sharp at every zoom, no key). Topographic: shaded relief and contour lines in feet, drawn in the browser from AWS Terrain Tiles (USGS 3DEP). Satellite: Mapbox imagery.
- Headline finding at the top; "About this map" panel (findings, definition of a coal company, sources, limits, privacy note, glossary, citation, downloads).
- "Color by": owner today, or year a coal company first bought the parcel (three waves: 1998–2003, 2007–2011, 2016–2021).
- Coal owners grouped by company, with the recorded name shown; deed citations as "Deed Book X, page Y"; nominal prices flagged; Latin abbreviations explained.
- Hatching for coal parcels (not color alone), keyboard focus handling, reduced-motion support, expandable phone panel, social preview image.
- Public downloads in `data/` (no private notes). `tools/build_data.py` rebuilds data.js and the downloads.

## v1.0 (20–21 Nov 2026), commit 8c998a0
- First public version: sidebar, parcel list and detail timelines, OpenStreetMap / USGS topo / Mapbox satellite base maps.
