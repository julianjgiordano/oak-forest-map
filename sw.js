/* Offline cache for the Oak Forest site (added 20 Dec 2026).
   Registered by assets/gate.js once a browser has unlocked the site. It keeps copies of the
   site's own files in the browser, so repeat visits open quickly and pages already seen work
   without a signal (useful in the field). Only this site's own files are kept: Mapbox satellite
   tiles, OpenFreeMap and the terrain tiles are never stored.
   - Pages (HTML) and assets/gate.js: network first, so a reader always gets the newest text when online; the saved
     copy is used only when offline.
   - Everything else (scripts, fonts, data, base-map and Through Time tiles): the saved copy is
     shown at once and refreshed in the background.
   To make every browser drop its old copies (e.g. after a big data change), raise VERSION. */
const VERSION = 'v3-2026-12-21';
const PAGES = 'oakforest-pages-' + VERSION;
const FILES = 'oakforest-files-' + VERSION;

self.addEventListener('install', () => self.skipWaiting());

self.addEventListener('activate', (event) => {
  event.waitUntil((async () => {
    for (const key of await caches.keys()) {
      if (key.startsWith('oakforest-') && key !== PAGES && key !== FILES) await caches.delete(key);
    }
    await self.clients.claim();
  })());
});

self.addEventListener('fetch', (event) => {
  const req = event.request;
  if (req.method !== 'GET') return;
  const url = new URL(req.url);
  if (url.origin !== self.location.origin) return;            // outside services: untouched
  if (url.pathname.endsWith('/sw.js')) return;
  if (req.headers.has('range')) return;                         // partial requests (video) go straight through

  // Pages and the password screen always come fresh when online (a new password takes effect at once).
  if (req.mode === 'navigate' || (req.headers.get('accept') || '').includes('text/html') || url.pathname.endsWith('/assets/gate.js')) {
    event.respondWith((async () => {
      try {
        const fresh = await fetch(req);
        if (fresh.ok) (await caches.open(PAGES)).put(req, fresh.clone());
        return fresh;
      } catch (e) {
        const saved = await caches.match(req, { ignoreSearch: true });
        if (saved) return saved;
        throw e;
      }
    })());
    return;
  }

  event.respondWith((async () => {
    const cache = await caches.open(FILES);
    const saved = await cache.match(req);
    const update = fetch(req).then((fresh) => {
      if (fresh.ok && fresh.type === 'basic') cache.put(req, fresh.clone());
      return fresh;
    });
    if (saved) {
      event.waitUntil(update.catch(() => {}));
      return saved;
    }
    return update;
  })());
});
