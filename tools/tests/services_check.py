"""Weekly check of the outside services the site depends on (added 20 Dec 2026).

Run by .github/workflows/sitecheck.yml every Monday, or by hand:
    python3 tools/tests/services_check.py
Asks each service for one small file, the way the pages do, and fails if any of
them does not answer with the right kind of file. GitHub emails the repo owner
when the scheduled run fails, so a broken base map or an expired Mapbox token is
noticed before a reader notices it.

Services (see claude/20-website-and-hosting.md):
  OpenFreeMap   style, label glyphs (fallback base map on /map/ and /through-time/; story opening)
  Mapbox        satellite tile and address search (public token, URL-restricted: sent with the site's Referer)
  AWS terrain   elevation tile (contours, hillshade)
  Live site     the password screen script on oakforest.juliangiordano.com
"""
import re, sys, urllib.request, urllib.error

SITE = 'https://oakforest.juliangiordano.com'
REF = SITE + '/map/'


def token():
    s = open('map/index.html').read()
    return re.search(r'pk\.[A-Za-z0-9._-]{40,}', s).group(0)


def checks():
    t = token()
    return [
        ('OpenFreeMap style', 'https://tiles.openfreemap.org/styles/positron', 'json'),
        ('OpenFreeMap glyphs', 'https://tiles.openfreemap.org/fonts/Noto%20Sans%20Regular/0-255.pbf', None),
        ('Mapbox satellite tile', f'https://api.mapbox.com/v4/mapbox.satellite/10/283/386@2x.jpg90?access_token={t}', 'image'),
        ('Mapbox address search', f'https://api.mapbox.com/search/geocode/v6/forward?q=Waynesburg&limit=1&access_token={t}', 'json'),
        ('AWS terrain tile', 'https://elevation-tiles-prod.s3.amazonaws.com/terrarium/10/283/386.png', 'image'),
        ('Live site gate.js', SITE + '/assets/gate.js', 'javascript'),
    ]


def main():
    bad = []
    for name, url, kind in checks():
        req = urllib.request.Request(url, headers={'Referer': REF, 'User-Agent': 'oak-forest-sitecheck'})
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                ct, n = r.headers.get('content-type', ''), len(r.read())
            ok = n > 0 and (kind is None or kind in ct)
            print(f"{'ok  ' if ok else 'FAIL'} {name}: HTTP {r.status}, {ct}, {n} bytes")
            if not ok:
                bad.append(name)
        except urllib.error.HTTPError as e:
            print(f'FAIL {name}: HTTP {e.code}'); bad.append(name)
        except Exception as e:
            print(f'FAIL {name}: {e}'); bad.append(name)
    print('ALL SERVICES ANSWERED' if not bad else 'NOT ANSWERING: ' + ', '.join(bad))
    sys.exit(1 if bad else 0)


if __name__ == '__main__':
    main()
