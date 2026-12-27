# Change log: Oak Forest project website

Every change is a commit on GitHub (Commits tab). To see or restore an earlier version, open a commit and click "Browse files", or ask Claude to restore it. Milestones are listed here by commit.

## v2.11 (27 Dec 2026): Through Time photographs lined up; the 1876 plat realigned; village outline 13.8 acres (Julian: "yes" to all three)
- through-time/tiles/: 15 of the 17 aerial years re-cut so every photograph sits on one frame, the USGS lidar of 2019 (1939, 1950, 1958, 1967, 1982, 1992, 2006, 2008, 2010, 2013, 2015, 2017, 2019, 2022, 2024). 2009 and 2018 already fitted. Typical leftover error in the village about 0.2 to 0.5 m (1939 about 0.8 m; before, up to 4.4 m). Positions only, no change of color. The earlier tiles stay in the git history.
- through-time/tiles/1876/: the plat placed again as a whole (shift, rotation and scale only, so the drawing keeps its shape), fitted to Main and Water Streets, Pursley Creek, the bridge and today's lot corners. The earlier placement, from five street points, drew the village about 8 percent too large. Now about 1 m across the streets and 5 to 10 m at the creek and the bridge (the bridge was 26 m off, now 5). 64 tiles; 17 tiles at the edge of the earlier, larger placement are removed.
- map/data/village_outline.json: the village outline follows the realigned plat: 13.8 acres (was 15.1). Same 24 parcels, 22 coal-owned. Drawn in the story opening.
- through-time/ captions and about/: the new errors and how the photographs and the plat were lined up; "an outline of about 14 acres" (was 15); the plat is drawn at "about 163 ft to the inch" (was 177).
- about/: the Through Time paragraph now says the property lines are from Greene County's own parcel map (they have been since v2.7; it still named the PA DEP parcel layer).
- sw.js: cache version raised so browsers drop the old tiles and outline.
- Not published: the graphics previews, the added power lines, the search-engine line and the R2 address stay on drafts.

## v2.10 (20 Dec 2026): Oak Forest defined from the historical record (Julian: "you have my okay")
- The village is now an outline (15.1 acres) drawn from the 1876 atlas plat and the 1961 USGS map. A parcel counts if at least 10 percent of it is inside, or if a building the 1961 map shows inside the outline stands on it: 24 parcels, 22 owned by coal companies (92 percent), 25 of 44 listed acres (56 percent). It was 26 of 31 parcels, 255 of 474 acres (54 percent), chosen during the deed research.
- Landing page, map/ and about/: wording and numbers. About explains the definition and gives the old count; the purchase waves are now 2007-2011 and 2016-2021 (the 1998-2003 purchases were on parcels beside the village).
- map/: "Oak Forest village" tag on the 24; "Beside Oak Forest" on the other 7 whose deeds were read (they keep their deed histories). beneath/ and story/ tooltips the same.
- map/data/village_outline.json: the new outline (story opening).
- data/oak_forest_parcels.geojson, data.js: in_village = the 24; new field deeds_read = the 31. data/oak_forest_village_deeds.csv unchanged.
- sw.js: cache version raised so browsers drop the old data files.
- Not published: the graphics previews, the vanished buildings and the R2 address stay on drafts.

## v2.9 (20 Dec 2026): map parcels as vector tiles; no OpenFreeMap at run time (Julian: "Publish both now")
- /map/ draws the 29,000 parcels from vector tiles (map/data/parcel_tiles/), only for the part of the county on screen; the parcel list (map/data/parcel_index.json) loads only when a search, an address or a link to a parcel needs it. First view about 1.1 MB instead of about 2.3 MB. map/data/parcels.json is no longer part of the site (it stays on Julian's Mac as the source; tools/make_parcel_tiles.py builds the tiles from it).
- Story opening map: state lines and state and city names from story/data/region.json (tools/make_story_region.py) and label fonts from the stored base map, instead of OpenFreeMap's live tiles; story rebuilt. The OpenFreeMap fallbacks in map/ and through-time/ removed, and tiles.openfreemap.org removed from every page's Content-Security-Policy.
- Page check: fails on links to OpenFreeMap, on parcels.json back in the site, or missing tiles; checks that /map/ draws parcels. Weekly services check no longer tests OpenFreeMap. README: map tiles section; analytics added to the "Publication day" checklist.

## v2.8.2 (20 Dec 2026): two small map fixes (Julian: "Please go ahead with publishing the red pin and lighter 2020s panels to the live site.")
- map/index.html: the address-search pin is a 30 × 40 px red pin with a white edge and centre dot (was a small dark teardrop); the 2020s longwall-panel shade is #4f4b45 (was #3f3c37) in the map and the legend.

## v2.8.1 (20 Dec 2026): password screen easier on phones (Julian: "you can push the phone friendly password screen to the live site")
- "Show password" box; no autocapitalize, autocorrect or autofill; a wrong try keeps what was typed; a second try with phone keyboard changes undone (curly quotes, long dashes, ellipsis, non-breaking and trailing spaces, Unicode form). Same password and hash.

## v2.8 (20 Dec 2026): site infrastructure (Julian: "go for it")
- Fonts (Inter, Source Serif 4) and MapLibre GL JS are served from the site itself (assets/fonts/, assets/vendor/) instead of Google Fonts and unpkg; the library files are byte-identical (same SRI hashes) and the pages look the same. The Content-Security-Policy no longer allows unpkg.com, fonts.googleapis.com or fonts.gstatic.com.
- Password screen, version 2: a new password, checked with a slow hash (PBKDF2-SHA-256, 600,000 rounds); every browser is asked once for the new password. tools/make_gate_hash.py makes the hash on Julian's own computer.
- New "page not found" page (404.html) with links to every page.
- Offline cache (sw.js): after unlocking, the site's own files are kept in the browser, so repeat visits open faster and pages already seen work without a signal. Pages and the password screen always come fresh when online; Mapbox and other outside tiles are never stored.
- Automatic checks on GitHub (.github/workflows/sitecheck.yml): the page check on every push to main or drafts, and a weekly check of OpenFreeMap, Mapbox, the terrain tiles and the live site (tools/tests/services_check.py).
- The story page keeps its own noindex tag while it is unlinked (tools/make_story.py). No noindex on the other pages yet (Julian, 20 Dec).
- Published from `drafts` by applying these changes to the live pages (not copying them), so unpublished work on `drafts` (vanished buildings, graphics previews) stays off the site.

## v2.7 (8 Dec 2026): the county's own parcel lines, Surface / Mines / Both, mines you can click; datasets v5.7 and v5.8
- Map: one switch at the bottom of the map, Surface · Mines · Both, replaces the layer checkboxes; the map opens on Surface (who owns the surface, no mining layers). Mines: permit areas, longwall panels by decade and older mined-out areas, with parcels as outlines; hovering or clicking a longwall panel or a mine's area opens a mine panel (DEP operator and permit, permit acres in Greene County, the county's longwall panels and the years they were finished). Both: owners and mines together; only parcels click, and every parcel panel ends with the mine beneath it. /map/#oak-forest/beneath opens the village in the Mines view. The mining key shows in Mines and Both only. The legend gives each coal group's share of the county's land.
- Map: parcel shapes now come from Greene County's own parcel map (the county's Vision Government Solutions parcel layer, downloaded 7 Dec), linked to the assessment records by parcel number. The Pennsylvania DEP shapes used before sat about 20 m (65 ft) south-west of the streets (NAD27 coordinates labelled as NAD83). Shapes are no longer simplified one by one, and the fill has no edge smoothing, so there are no hairline gaps or light seams between neighbouring parcels.
- Map, search: the box sits over the map, top left. The county's published property addresses are matched first (map/data/addresses.json: house number and street with the parcel number only; no mailing addresses); the pin stays where Mapbox puts the address and the matched parcel opens, otherwise the parcel under the pin or the nearest.
- County totals (dataset v5.7): two accounts sharing a tax number are separate half interests in one farm and both are now counted: coal companies 51,920.3 acres (was 51,829.9), Iron Senergy and predecessors 16,368.2 (was 16,277.8); still 14.2 percent of listed acreage and 14.1 percent of the county's land. Dataset v5.8: 143 records whose sales history the first collection had missed were added; 2,360 parcels have had a coal-company owner (was 2,359); no acreage total changes.
- About page, "Above the mines": recomputed on the county's parcel map, counting each record in proportion to how much of its parcel lies above the panels: about a quarter of the surface (25 percent; 24.9 percent by listed acreage, 24.5 percent by drawn area; was 24 percent). Property-map paragraph, sources (county parcel layer, address search), the acreage-check paragraph and the privacy paragraph (the search keeps the county's property addresses) brought up to date.
- Panel 75 in 3D and the story: each house links to its parcel on the county's parcel map (20 of 54 buildings had pointed to the neighbouring lot). The village parcel download (data/oak_forest_parcels.geojson), which Through Time also draws, now has the county's shapes (same 78 parcels and fields).
- Not published: the coal-purchases preview page and the vanished buildings in Through Time stay on drafts.

## v2.6 (6 Dec 2026): a simpler county map with address search
- Map: one search box for an address, an owner or a parcel number. Addresses are found through Mapbox (results inside Greene County only; Mapbox often estimates a house's position along its road); choosing one flies there, drops a pin and opens the parcel under it. Typed addresses are not stored by this site; the About box says so.
- Map: the "Coal purchases over time" player is off the map (it is being turned into a story graphic). The Topographic base map and the game-land colours and switch are gone (game lands are not coloured on this map; a Game Commission parcel still says so in its text, including a purchase from a coal company; game lands get their own story graphic later). The dashed Oak Forest outline and the map's own "Oak Forest" label are gone (the base map names the village). Switches: Mine permit areas, Longwall panels (shaded by the decade they were finished, drawn under the ownership colours, with a small key; hover gives panel, mine and year) and Older mined-out areas. An "Oak Forest" button on the map replaces the "Go to" list.
- Map, parcel panel: the mining facts in their own "Beneath this parcel" box (permit area, panels above with years, older mine beneath); the legend and switches fold away while a parcel is open. On phones the search comes right after the title. The About box keeps method, sources, limits and privacy; the findings bullets move to the story.

## v2.5 (6 Dec 2026): Panel 75's measured sinking, the seam floor and the coal-and-rock column
- Panel 75 in 3D and the story: the ground's sinking over panel 75 is now modelled on the sinking measured between the 2006 PAMAP and 2019 USGS lidar surveys over 20 earlier Cumberland panels (mined 2007–2019): about 4¾ ft over the middle (was 4 ft), half that about 200 ft inside the edges (was 70 ft), fading out 200–300 ft beyond them, with the pillars between panels 74 and 75 sinking about 0.7 ft. Timing after U.S. Bureau of Mines RI 9552 (1995): about 15% as the face passes, about 90% at the centre two weeks later, the rest over the following months (was a small part as the face passed and the rest over about seven months). Panel 75 was mined after both surveys, so its own sinking is not measured. Story: house cards say about 3½ ft at three weeks and about 4 ft after months; the crack and damage timing follows the new trough; the Part 1 contour note. About page: new subsidence section with the method and its limits.
- The coal seam's floor follows a smooth surface fitted through 1,429 Pennsylvania DEP seam-elevation points from the Cumberland Mine map sheets near the panel (typical error about 3 ft; the old surface about 5 ft), showing rolls in the seam of up to about 15 ft. Data: seam_grid in beneath/data/p75.json (tools/seam/fit_seam_grid.py).
- The coal and rock beside the shearer in the close-up follow published descriptions of the Pittsburgh seam at Cumberland and the USGS geologic map of the Oak Forest quadrangle (Roen 1972, I-699): the 7 ft main bench in three benches with thin partings, about a foot of draw slate, roof coal and a rider coal in dark shale, then limestone with claystone from about 15 ft up, the thin Redstone coal at about 41 ft and more limestone above (was siltstone and sandstone). About page: the beds and their sources; tools/seam/strata_sources.md.
- A small shed in Oak Forest (structure 3950 on Cumberland Mine sheet 31-4) added.
- Tools: tools/tests/sitecheck.py (page check, desktop and phone) and tools/publish.py (build main from main plus chosen files); README section on how the site is built.

## v2.4 (6 Dec 2026): power lines from lidar, the story on phones, a stored base map, privacy contact, "Above the mines"
- Panel 75 in 3D and the story: the power lines are now drawn from the USGS 3DEP 2019 lidar instead of OpenStreetMap. The Pursley 138 kV line: a double-circuit tubular steel pole (111 ft) north of the substation, the two dead-end poles (93 and 99 ft) where the circuits split, and the slack spans to the substation gantries. The two distribution lines across the panel: 21 wood poles (about 35 to 46 ft) in the cleared corridor. Each wire hangs between its two measured attachment heights with its measured sag (for example 14 ft over the 750 ft 138 kV span). Pole fittings and the gantries are drawn in a general way.
- Data: power3d in beneath/data/p75.json, built by tools/build_beneath_power.py. About page: the power-line source line.
- The story on portrait phones: in the house chapter a wider lens, a closer camera and trees in front cut away, so the house fills the screen; the picture sits between the readout and the card; a portrait framing for the porch and foundation step; labels wrap; the whole-panel views no longer cut off the west end. Desktop unchanged.
- Map and Through Time: the grey base map now loads from a copy stored on this site (assets/basemap/: OpenFreeMap positron style, Greene County, zoom 0–14, OpenStreetMap data of 22 November 2026) instead of OpenFreeMap's servers, so it keeps working if that service is down. Same look.
- Names and privacy: a contact email for corrections and requests to withhold a name (julian.giordano1@gmail.com), what a withheld name looks like ("Private owner"), and a note that earlier versions stay in the public version history. On the map's About box and the About page.
- About page: new paragraph "Above the mines": above the longwall panels of the five operating mines, coal companies own about a quarter of the surface (24 percent), against 14 percent of the county.
- The county-wide data downloads prepared on 4 Dec are not published (withdrawn 6 Dec; data/greene/ removed).

## v2.3.1 (6 Dec 2026): password screen
- Every page (/, /map/, /through-time/, /beneath/, /story/, /about/) now opens with a password box (assets/gate.js, loaded first in each page's head). Until the password is entered, nothing else on the page loads (no maps, tiles or 3D). The browser remembers the password, so the other pages open without asking again.
- A screen for casual visitors, not encryption: the repository stays public (Julian's choice), and only a hash of the password is in the code. Search-engine settings unchanged.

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
