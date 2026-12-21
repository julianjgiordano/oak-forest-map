"""Make the map's parcels as vector tiles (map/data/parcel_tiles/) and the small search list
(map/data/parcel_index.json) from the county parcels file (GeoJSON). Since 20 Dec 2026 /map/ draws its parcels
from these (Julian: "I like it!"), and parcels.json itself is no longer part of the site: it stays on Julian's Mac
as the source, where build_web_data_vgsi_v3.py writes it:
    1 Our Work/Greene County Web Map/01_Data/web_vgsi3/parcels.json

Needs tippecanoe (Homebrew: brew install tippecanoe). Run from the web folder on the Mac:
    python3 tools/make_parcel_tiles.py .                 (finds the source above)
    python3 tools/make_parcel_tiles.py . <parcels.json>  (any other source file)
Rerun whenever the source changes; the page check compares the list's src_md5 with the source when it can see it.
"""
import hashlib, json, os, shutil, subprocess, sys

W = sys.argv[1] if len(sys.argv) > 1 else '.'
D = os.path.join(W, 'map', 'data')
# The source: an explicit path, else the Mac's build output next to the web folder (web = 1 Our Work/Oak Forest Property Map/web).
SRC_DEFAULT = os.path.join(W, '..', '..', 'Greene County Web Map', '01_Data', 'web_vgsi3', 'parcels.json')
src = sys.argv[2] if len(sys.argv) > 2 else SRC_DEFAULT
if not os.path.exists(src):
    sys.exit('parcels source not found: ' + src + ' (pass its path as the second argument)')
tc = shutil.which('tippecanoe') or '/opt/homebrew/bin/tippecanoe'

# Tiles: zoom 7 (whole county) to 15; the map zooms past 15 by enlarging the zoom-15 tiles, which keep
# full detail. Every parcel is kept at every zoom (no dropping of small or crowded shapes), and shared
# borders are simplified together so no slivers open between neighbours. Zooms 7-14 store half the coordinate
# detail (-D11, 20 Dec 2026: still finer than a screen pixel at those zooms); zoom 15 keeps full detail.
# Written as a folder of small files (map/data/parcel_tiles/{z}/{x}/{y}.pbf.json), not one .pmtiles file:
# Cloudflare Pages (the private preview) ignores byte-range requests, which a single .pmtiles file needs
# (checked 20 Dec 2026; GitHub Pages does serve ranges). Tiles are written uncompressed and named .json so
# that GitHub Pages and Cloudflare both compress them on the way out (they don't for .pbf); the contents
# are ordinary Mapbox vector tiles and MapLibre reads them by URL, whatever the name.
out = os.path.join(D, 'parcel_tiles')
if os.path.exists(out): shutil.rmtree(out)
subprocess.run([tc, '-e', out, '--force', '-l', 'parcels', '-Z7', '-z15',
                '-D11', '--no-feature-limit', '--no-tile-size-limit', '--no-tiny-polygon-reduction',
                '--detect-shared-borders', '--no-tile-compression', '--quiet', src], check=True)
n = 0
for d, _, fs in os.walk(out):
    for f in fs:
        if f.endswith('.pbf'):
            os.rename(os.path.join(d, f), os.path.join(d, f[:-4] + '.pbf.json')); n += 1

# Search list: one row per parcel, [pid, group, owner, acres, west, south, east, north, extra fields or 0].
def bbox(g):
    xs, ys = [], []
    def walk(c):
        if isinstance(c[0], (int, float)): xs.append(c[0]); ys.append(c[1])
        else:
            for x in c: walk(x)
    walk(g['coordinates'])
    return [round(min(xs), 5), round(min(ys), 5), round(max(xs), 5), round(max(ys), 5)]

rows = []
for f in json.load(open(src))['features']:
    p = dict(f['properties'])
    if not f.get('geometry'): continue
    row = [p.pop('i'), p.pop('g'), p.pop('o'), p.pop('a')] + bbox(f['geometry'])
    row.append(p or 0)
    rows.append(row)
src_md5 = hashlib.md5(open(src, 'rb').read()).hexdigest()  # the page check compares this with the source
json.dump({'v': 1, 'src_md5': src_md5, 'n': len(rows), 'r': rows}, open(os.path.join(D, 'parcel_index.json'), 'w'), separators=(',', ':'))
print('parcel_tiles', n, 'tiles,', 'parcel_index.json', os.path.getsize(os.path.join(D, 'parcel_index.json')), 'rows', len(rows))
