"""Make story/data/region.json: the state lines, state names and city names that the story's opening map draws
(20 Dec 2026). Until then they came live from OpenFreeMap's planet tiles; now the site serves them itself.

  - State lines: Natural Earth 1:10m admin-1 lines (public domain), US only, clipped to the region around Greene County.
  - State names: Natural Earth 1:50m admin-1 label points.
  - City names: the place points in the site's own stored base map tiles (assets/basemap/tiles, OpenMapTiles /
    OpenStreetMap), for the nine cities the story names. "Washington" is Washington, Pa. (the story's own list
    filtered by name, which could also pick up Washington, D.C.).

Usage (Natural Earth files from github.com/nvkelso/natural-earth-vector, folder geojson/):
    python3 tools/make_story_region.py . ne_10m_admin_1_states_provinces_lines.geojson ne_50m_admin_1_states_provinces.geojson
Needs: pip install mapbox-vector-tile
"""
import glob, json, math, os, sys
import mapbox_vector_tile as mvt

W, LINES, STATES = sys.argv[1], sys.argv[2], sys.argv[3]
BOX = (-86.0, 36.0, -74.0, 43.5)  # west, south, east, north: wider than any view of the opening, phone included
CITIES = ['Pittsburgh', 'Morgantown', 'Wheeling', 'Fairmont', 'Washington', 'Uniontown', 'Steubenville', 'Clarksburg', 'Waynesburg']
NEAR = (-80.2, 39.9)  # Greene County: pick the copy of a name nearest to here (Washington, Pa., not D.C.)

def inside(x, y): return BOX[0] <= x <= BOX[2] and BOX[1] <= y <= BOX[3]

def clip_line(coords):
    """Split a line into runs whose points fall inside BOX (with one point of margin each side)."""
    runs, cur = [], []
    for i, (x, y) in enumerate(coords):
        keep = inside(x, y) or (i + 1 < len(coords) and inside(*coords[i + 1][:2])) or (i > 0 and inside(*coords[i - 1][:2]))
        if keep: cur.append([round(x, 4), round(y, 4)])
        elif cur: runs.append(cur); cur = []
    if cur: runs.append(cur)
    return [r for r in runs if len(r) > 1]

feats = []
for f in json.load(open(LINES))['features']:
    p = f['properties']
    if (p.get('ADM0_A3') or p.get('adm0_a3')) != 'USA' or not f.get('geometry'): continue
    g = f['geometry']; parts = [g['coordinates']] if g['type'] == 'LineString' else g['coordinates']
    for part in parts:
        for run in clip_line(part):
            feats.append({'type': 'Feature', 'properties': {'kind': 'state_line'}, 'geometry': {'type': 'LineString', 'coordinates': run}})

for f in json.load(open(STATES))['features']:
    p = f['properties']
    if p.get('adm0_a3') != 'USA': continue
    x, y = p.get('longitude'), p.get('latitude')
    if x is None or not inside(x, y) or p['name'] == 'District of Columbia': continue  # too small to label at these zooms
    feats.append({'type': 'Feature', 'properties': {'kind': 'state_label', 'name': p['name']},
                  'geometry': {'type': 'Point', 'coordinates': [round(x, 4), round(y, 4)]}})

def t2ll(z, x, y, px, py, ext):
    n = 2 ** z; lon = (x + px / ext) / n * 360 - 180; yy = y + 1 - py / ext
    return lon, math.degrees(math.atan(math.sinh(math.pi * (1 - 2 * yy / n))))

best = {}
for z in range(5, 11):
    for path in glob.glob(os.path.join(W, f'assets/basemap/tiles/{z}/*/*.pbf')):
        x = int(path.split('/')[-2]); y = int(os.path.basename(path)[:-4])
        pl = mvt.decode(open(path, 'rb').read()).get('place')
        if not pl: continue
        for f in pl['features']:
            nm = f['properties'].get('name')
            if nm in CITIES and f['geometry']['type'] == 'Point':
                lon, lat = t2ll(z, x, y, *f['geometry']['coordinates'], pl.get('extent', 4096))
                d = math.hypot(lon - NEAR[0], lat - NEAR[1])
                if nm not in best or d < best[nm][0] - 0.05: best[nm] = (d, lon, lat)
missing = [c for c in CITIES if c not in best]
assert not missing, missing
for nm in CITIES:
    _, lon, lat = best[nm]
    feats.append({'type': 'Feature', 'properties': {'kind': 'city', 'name': nm},
                  'geometry': {'type': 'Point', 'coordinates': [round(lon, 4), round(lat, 4)]}})

os.makedirs(os.path.join(W, 'story', 'data'), exist_ok=True)
out = os.path.join(W, 'story', 'data', 'region.json')
json.dump({'type': 'FeatureCollection', 'features': feats}, open(out, 'w'), separators=(',', ':'))
print(out, os.path.getsize(out), 'bytes;', sum(f['properties']['kind'] == 'state_line' for f in feats), 'line runs;',
      [f['properties']['name'] for f in feats if f['properties']['kind'] == 'state_label'])
