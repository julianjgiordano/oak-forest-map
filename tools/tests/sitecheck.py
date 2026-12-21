"""Page check for the Oak Forest site (added 6 Dec 2026).

Run before every publish, on the folder that is about to be pushed:
    python3 tools/tests/sitecheck.py <site folder> [--port 8821] [--shots <folder>]

Checks (20 Dec 2026: also no Google Fonts or unpkg links, the site font loads, and the graphics preview pages)
  static   every page loads assets/gate.js right after its Content-Security-Policy tag;
           every same-origin file a page links to exists.
  locked   with no password stored, /map/ shows the password box and makes no
           request outside the site.
  pages    with the password stored, each page (/, /map/, /map/#oak-forest,
           /through-time/, /beneath/, /story/, /about/) at desktop 1400x900 and
           phone 390x844: no uncaught JavaScript errors, no CSP violations, no
           missing site files (HTTP >= 400), page no wider than the screen.
Exit code 0 when everything passes; otherwise the problems are listed.

Needs Python Playwright and a Chrome (default /usr/bin/google-chrome; set CHROME).
Runs in Claude's cloud workspace. That workspace reaches GitHub but not unpkg or
OpenFreeMap, so MapLibre 5.24.1 is taken from the GitHub release zip (same file,
same SRI hash as the unpkg copy the pages load) and cached in tools/tests/.cache/;
outside requests are blocked, so satellite tiles and OpenFreeMap never load here.
The stored base map (assets/basemap/) does load, which is a useful check in itself.
"""
import sys, os, re, time, json, asyncio, argparse, subprocess, zipfile, io, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
CACHE = os.path.join(HERE, '.cache')
ML_VER = '5.24.1'
ML_ZIP = f'https://github.com/maplibre/maplibre-gl-js/releases/download/v{ML_VER}/dist.zip'
PAGES = ['', 'map/', 'map/#oak-forest', 'through-time/', 'beneath/', 'story/', 'about/']
HTML = ['index.html', 'map/index.html', 'through-time/index.html', 'beneath/index.html',
        'story/index.html', 'about/index.html']
# Unlinked preview pages: checked when they exist (they are on `drafts`, not on `main`).
EXTRA_PAGES = ['graphics/static/', 'graphics/coal-purchases/']
# Single-file pages outside PAGES (20 Dec 2026: map/tiles.html, the old tiles test page, now only points to /map/).
EXTRA_FILES = ['map/tiles.html']
# The "page not found" page (20 Dec 2026), served by GitHub Pages for any missing address.
NOT_FOUND = '404.html'
# Since 20 Dec 2026 fonts and MapLibre are served from the site itself (assets/fonts/, assets/vendor/).
# No page may go back to these hosts.
BANNED_HOSTS = ['fonts.googleapis.com', 'fonts.gstatic.com', 'unpkg.com', 'tiles.openfreemap.org']  # OpenFreeMap: 20 Dec 2026, all maps use stored files


def gate_hash(root):
    # The value an unlocked browser stores: HASH2 (PBKDF2, since 20 Dec 2026) if set, else HASH.
    s = open(os.path.join(root, 'assets/gate.js')).read()
    h2 = re.search(r"HASH2\s*=\s*'([0-9a-f]{64})'", s)
    if h2:
        return h2.group(1)
    return re.search(r"HASH\s*=\s*'([0-9a-f]{64})'", s).group(1)


def ensure_maplibre():
    js, css = os.path.join(CACHE, 'maplibre-gl.js'), os.path.join(CACHE, 'maplibre-gl.css')
    if not (os.path.exists(js) and os.path.exists(css)):
        os.makedirs(CACHE, exist_ok=True)
        z = zipfile.ZipFile(io.BytesIO(urllib.request.urlopen(ML_ZIP).read()))
        open(js, 'wb').write(z.read('dist/maplibre-gl.js'))
        open(css, 'wb').write(z.read('dist/maplibre-gl.css'))
    return js, css


def html_pages(root):
    return HTML + [p + 'index.html' for p in EXTRA_PAGES if os.path.exists(os.path.join(root, p, 'index.html'))] + \
        [p for p in EXTRA_FILES if os.path.exists(os.path.join(root, p))] + \
        ([NOT_FOUND] if os.path.exists(os.path.join(root, NOT_FOUND)) else [])


def static_checks(root):
    problems = []
    # Map tiles (20 Dec 2026): /map/ draws parcels from map/data/parcel_tiles/ and parcel_index.json. The
    # county parcels file is not part of the site any more; it stays on the Mac as the source
    # (Greene County Web Map/01_Data/web_vgsi3/parcels.json). When the check runs in the Mac web copy it can see
    # the source, and the tiles must have been built from it (the list records the source's md5).
    pi = os.path.join(root, 'map/data/parcel_index.json')
    if os.path.exists(os.path.join(root, 'map/data/parcels.json')):
        problems.append('map/data/parcels.json is in the site: it is no longer served (the map uses tiles); keep it only as the Mac source')
    if not (os.path.exists(pi) and os.path.isdir(os.path.join(root, 'map/data/parcel_tiles'))):
        problems.append('map tiles missing: map/data/parcel_index.json or map/data/parcel_tiles/')
    src = os.path.join(root, '..', '..', 'Greene County Web Map', '01_Data', 'web_vgsi3', 'parcels.json')
    if os.path.exists(pi) and os.path.exists(src):
        import hashlib
        got = json.load(open(pi)).get('src_md5')
        if got != hashlib.md5(open(src, 'rb').read()).hexdigest():
            problems.append('map tiles are out of date: rerun tools/make_parcel_tiles.py (the parcels source changed)')
    for p in html_pages(root):
        s = open(os.path.join(root, p)).read()
        for host in BANNED_HOSTS:
            if host in s:
                problems.append(f'{p}: still refers to {host} (fonts and MapLibre are served from assets/)')
        csp, gate = s.find('Content-Security-Policy'), s.find('assets/gate.js')
        # noindex (Julian, 20 Dec 2026): on `drafts` every page has it; the live site does not yet (his call).
        # Where it is present it must sit before the gate line, or the gate turns it into hidden text.
        robots = s.find('name="robots" content="noindex')
        if gate >= 0 and robots > gate:
            problems.append(f'{p}: noindex tag after the password screen (it would not count)')
        if gate < 0 and robots >= 0:
            problems.append(f'{p}: no password screen but still noindex (the public page would stay out of search)')
        if gate < 0 or gate < csp:
            problems.append(f'{p}: gate line missing or before the CSP tag')
        for href in re.findall(r'(?:src|href)="(\.\./[^"#?]+|[a-z][^":#?]*\.(?:js|css|json|png|jpg|svg|ico|csv|geojson))"', s):
            if '${' in href:
                continue
            f = os.path.normpath(os.path.join(root, os.path.dirname(p), href))
            if not os.path.exists(f):
                problems.append(f'{p}: links to a missing file {href}')
    return problems


async def browser_checks(root, port, shots):
    from playwright.async_api import async_playwright
    js, css = ensure_maplibre()
    h = gate_hash(root)
    problems = []

    async def route(r):
        u = r.request.url
        if f'unpkg.com/maplibre-gl@{ML_VER}' in u:
            f, ct = (css, 'text/css') if u.endswith('.css') else (js, 'application/javascript')
            return await r.fulfill(path=f, headers={'content-type': ct, 'access-control-allow-origin': '*'})
        if u.startswith(f'http://127.0.0.1:{port}'):
            return await r.continue_()
        return await r.abort()

    async with async_playwright() as pw:
        br = await pw.chromium.launch(executable_path=os.environ.get('CHROME', '/usr/bin/google-chrome'),
                                      args=['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader'])
        ctx = await br.new_context(); reqs = []
        ctx.on('request', lambda r: reqs.append(r.url)); await ctx.route('**/*', route)
        pg = await ctx.new_page(); await pg.goto(f'http://127.0.0.1:{port}/map/'); await pg.wait_for_timeout(1500)
        if not await pg.query_selector('#of-gate'):
            problems.append('locked /map/: no password box')
        ext = [u for u in reqs if not u.startswith(f'http://127.0.0.1:{port}')]
        if ext:
            problems.append(f'locked /map/: requests outside the site {ext[:3]}')
        await ctx.close()
        for phone in (False, True):
            ctx = await br.new_context(viewport={'width': 390, 'height': 844} if phone else {'width': 1400, 'height': 900},
                                       is_mobile=phone, has_touch=phone)
            await ctx.add_init_script(f"try{{localStorage.setItem('oakforest-gate','{h}')}}catch(e){{}}")
            await ctx.route('**/*', route)
            for path in PAGES + [p for p in EXTRA_PAGES if os.path.exists(os.path.join(root, p, 'index.html'))] + \
                    [p for p in EXTRA_FILES if os.path.exists(os.path.join(root, p))] + \
                    ([NOT_FOUND] if os.path.exists(os.path.join(root, NOT_FOUND)) else []):
                pg = await ctx.new_page(); errs, bad = [], []
                pg.on('pageerror', lambda e: errs.append(str(e)[:200]))
                pg.on('console', lambda m: errs.append('CSP: ' + m.text[:200]) if 'Content Security Policy' in m.text else None)
                pg.on('response', lambda r: bad.append(f'{r.status} {r.url}')
                      if r.url.startswith(f'http://127.0.0.1:{port}') and r.status >= 400 else None)
                await pg.goto(f'http://127.0.0.1:{port}/{path}'); await pg.wait_for_timeout(7000)
                sw, vw = await pg.evaluate('[document.documentElement.scrollWidth, innerWidth]')
                if path == 'map/':  # 20 Dec 2026: parcels come as tiles; at least some must be on screen
                    n = await pg.evaluate("(()=>{try{return map.querySourceFeatures('parcels',{sourceLayer:'parcels'}).length}catch(e){return -1}})()")
                    if n <= 0:
                        errs.append(f'no parcels drawn from the tiles ({n})')
                fams = await pg.evaluate("[...document.fonts].filter(f => f.status === 'loaded').map(f => f.family.replace(/[\"']/g, ''))")
                if 'Inter' not in fams:
                    errs.append(f'the site font Inter did not load (loaded: {sorted(set(fams))})')
                tag = ('phone' if phone else 'desk') + '_' + (path.strip('/').replace('/', '_').replace('#', '-') or 'home')
                if shots:
                    await pg.screenshot(path=os.path.join(shots, tag + '.png'))
                problems += [f'{tag}: {e}' for e in errs] + [f'{tag}: {b}' for b in bad]
                if sw > vw + 1:
                    problems.append(f'{tag}: page wider than the screen ({sw} > {vw})')
                print(tag, 'ok' if not (errs or bad) else 'PROBLEMS', flush=True)
                await pg.close()
            await ctx.close()
        await br.close()
    return problems


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('root'); ap.add_argument('--port', type=int, default=8821); ap.add_argument('--shots')
    a = ap.parse_args(); root = os.path.abspath(a.root)
    if a.shots:
        os.makedirs(a.shots, exist_ok=True)
    problems = static_checks(root)
    srv = subprocess.Popen([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'serve.py'), str(a.port)], cwd=root,
                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    time.sleep(1)
    try:
        problems += asyncio.run(browser_checks(root, a.port, a.shots))
    finally:
        srv.terminate()
    print('\n'.join(problems) if problems else 'ALL CHECKS PASSED')
    sys.exit(1 if problems else 0)


if __name__ == '__main__':
    main()
