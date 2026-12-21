"""RETIRED 20 Dec 2026: map/index.html is now the tiles version itself (Julian: "I like it!"), so there is
nothing left to convert, and map/tiles.html is only a pointer to /map/. Kept for the record; running it stops.

Was: build map/tiles.html, the map drawn from vector tiles, from map/index.html (test of 20 Dec 2026,
Julian: "yes please"). Everything else on the page is the real map's; only how parcels arrive changes:
  - parcel shapes come as tiles (data/parcel_tiles/), only for the part of the county on screen;
  - owners, acres and outlines' extents come from a small list (data/parcel_index.json), fetched only when
    needed: a search, an address, a link to a parcel, or a "same deed" link (20 Dec 2026: most visitors
    never download it; clicking a parcel on the map uses the tile's own fields);
  - matching an address to the parcel under it uses the shapes on screen (the map moves there first).
Run from the web folder after make_parcel_tiles.py:  python3 tools/make_tiles_test.py .
"""
import os, sys
sys.exit('make_tiles_test.py is retired (20 Dec 2026): map/index.html already draws parcels from tiles. Edit map/index.html directly.')
W = sys.argv[1] if len(sys.argv) > 1 else '.'
s = open(os.path.join(W, 'map', 'index.html')).read()

def R(a, b, cnt=1):
    global s
    assert s.count(a) == cnt, (s.count(a), a[:90]); s = s.replace(a, b)

R('<title>', '<title>Tiles test · ')
R('<div id="loading">Loading 29,000 parcels…</div>', '<div id="loading">Loading the map…</div>')

# Data: everything but parcels as before; parcels' list on demand.
R("const ready=Promise.all(['parcels','mines',", "const ready=Promise.all(['mines',")
R(" P=DATA.parcels;P.features.forEach(f=>byPid[f.properties.i]=f);\n", "")
R("const DATA={};\n", """const DATA={};
// Tiles test (20 Dec 2026): parcel shapes as vector tiles; the parcel list (owner, acres, extent) loads separately.
let idxP=null;
const idx=()=>idxP||(idxP=fetch('data/parcel_index.json').then(r=>{if(!r.ok)throw new Error('parcel_index '+r.status);return r.json()}).then(d=>{
 P={features:d.r.map(r=>{const p=Object.assign({i:r[0],g:r[1],o:r[2],a:r[3]},r[8]||{});const f={properties:p,_bb:[[r[4],r[5]],[r[6],r[7]]]};byPid[p.i]=f;return f})};
 if(document.activeElement===q&&q.value.trim())renderList()}));
const TP={};  // fields of parcels clicked on the map, from the tiles (so a click needs no parcel list)
let TF=[];  // shapes on screen, by parcel, for matching an address to the parcel under it
async function tilesAround(lon,lat){
 map.jumpTo({center:[lon,lat],zoom:Math.max(map.getZoom(),15.5)});
 await new Promise(r=>{map.once('idle',r);setTimeout(r,4000)});
 const g={};for(const f of map.querySourceFeatures('parcels',{sourceLayer:'parcels'})){const i=f.properties.i;if(!i)continue;const t=f.geometry.type;
  (g[i]=g[i]||[]).push(...(t==='Polygon'?[f.geometry.coordinates]:t==='MultiPolygon'?f.geometry.coordinates:[]))}
 TF=Object.entries(g).map(([i,c])=>({properties:{i},geometry:{type:'MultiPolygon',coordinates:c}}))}
""")
R(" if(!P||map.getSource('parcels'))return;", " if(map.getSource('parcels'))return;")
R("map.addSource('parcels',{type:'geojson',data:P,promoteId:'i',tolerance:0.2});",
  "map.addSource('parcels',{type:'vector',tiles:[location.href.replace(/[#?].*$/,'').replace(/[^/]*$/,'')+'data/parcel_tiles/{z}/{x}/{y}.pbf.json'],minzoom:7,maxzoom:15,bounds:[-80.53,39.71,-79.89,40.03],promoteId:{parcels:'i'}});")
for lid in ['fill', 'line', 'sel', 'near']:
    R(f"map.addLayer({{id:'{lid}',type:", f"map.addLayer({{'source-layer':'parcels',id:'{lid}',type:")
R("{source:'parcels',id:hov}", "{source:'parcels',sourceLayer:'parcels',id:hov}", 3)
R("else if(h&&byPid[h])select(h,true)}));", "else if(h)idx().then(()=>{if(byPid[h])select(h,true)})}));")
R("q.addEventListener('input',()=>{geocode(q.value.trim().toLowerCase());ready.then(renderList)});",
  "q.addEventListener('input',()=>{geocode(q.value.trim().toLowerCase());renderList();idx().then(renderList)});")
R("q.addEventListener('focus',()=>{if(q.value.trim())ready.then(renderList)});",
  "q.addEventListener('focus',()=>{if(q.value.trim())idx().then(renderList)});")
R(" if(!pid)return;const f=byPid[pid];if(!f)return;sel=pid;", " if(!pid)return;if(!byPid[pid]&&!(TP[pid]&&!fly))await idx();const f=byPid[pid]||{properties:TP[pid]};if(!f.properties)return;sel=pid;")
R("if(fly)map.fitBounds(bboxOf(f.geometry),", "if(fly)map.fitBounds(f._bb,")
R("map.on('click','fill',e=>{if(view==='mines')return;const i=e.features[0].properties.i;if(i)select(i,false)});",
  "map.on('click','fill',e=>{if(view==='mines')return;const i=e.features[0].properties.i;if(i){TP[i]=e.features[0].properties;select(i,false)}});")
R("const also=r.also.filter(x=>byPid[x]);", "const also=r.also.filter(x=>!P||byPid[x]);")
R(" if(h.type==='address'){\n  if(!ADDR)", " if(h.type==='address'){\n  await idx();\n  if(!ADDR)")
R("  if(!pid)pid=parcelAt(h.lon,h.lat);", "  if(!pid){await tilesAround(h.lon,h.lat);pid=parcelAt(h.lon,h.lat)}")
R(" for(const f of P.features){const g=f.geometry;if(!g||!f.properties.i)continue;", " for(const f of TF){const g=f.geometry;if(!g||!f.properties.i)continue;")
R(" for(const f of P.features){const p=f.properties;if(!p.i)continue;if(!f._bb)", " for(const f of TF){const p=f.properties;if(!p.i)continue;if(!f._bb)")
R("const b=bboxOf(byPid[pid].geometry);", "const b=byPid[pid]._bb;")
assert 'P.features.forEach' not in s and "type:'geojson',data:P" not in s
open(os.path.join(W, 'map', 'tiles.html'), 'w').write(s)
print('map/tiles.html', len(s))
