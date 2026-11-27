// Service Worker: App offline verfügbar machen. Version ändert sich bei jedem Build.
const CACHE = 'ferienplaner-8bcf8e62a4';
const FONT_CACHE = 'ferienplaner-fonts';
const PRECACHE = ["./", "index.html", "manifest.webmanifest", "icon-192.png", "icon-512.png", "apple-touch-icon.png", "favicon-32.png", "img/amsterdam.jpg", "img/athen.jpg", "img/barcelona.jpg", "img/berlin.jpg", "img/budapest.jpg", "img/dubai.jpg", "img/dubrovnik.jpg", "img/edinburgh.jpg", "img/florenz.jpg", "img/genf.jpg", "img/hamburg.jpg", "img/interlaken.jpg", "img/istanbul.jpg", "img/kopenhagen.jpg", "img/lissabon.jpg", "img/london.jpg", "img/luzern.jpg", "img/madrid.jpg", "img/mailand.jpg", "img/muenchen.jpg", "img/new-york.jpg", "img/nizza.jpg", "img/palma.jpg", "img/paris.jpg", "img/porto.jpg", "img/prag.jpg", "img/rom.jpg", "img/sevilla.jpg", "img/tokio.jpg", "img/venedig.jpg", "img/wien.jpg", "img/zermatt.jpg", "img/zuerich.jpg"];

self.addEventListener('install', e => {
  e.waitUntil(caches.open(CACHE).then(c => c.addAll(PRECACHE)).then(() => self.skipWaiting()));
});
self.addEventListener('activate', e => {
  e.waitUntil(caches.keys().then(keys => Promise.all(keys.filter(k => k !== CACHE && k !== FONT_CACHE).map(k => caches.delete(k)))).then(() => self.clients.claim()));
});
self.addEventListener('fetch', e => {
  const req = e.request;
  if (req.method !== 'GET') return;
  const url = new URL(req.url);
  // Seite: zuerst Netz (für Updates), sonst Cache
  if (req.mode === 'navigate') {
    e.respondWith(fetch(req).then(r => { const copy = r.clone(); caches.open(CACHE).then(c => c.put('index.html', copy)); return r; })
      .catch(() => caches.match('index.html')));
    return;
  }
  // Schriften von Google Fonts: Cache, im Hintergrund auffrischen
  if (url.hostname === 'fonts.googleapis.com' || url.hostname === 'fonts.gstatic.com') {
    e.respondWith(caches.open(FONT_CACHE).then(c => c.match(req).then(hit => {
      const net = fetch(req).then(r => { c.put(req, r.clone()); return r; }).catch(() => hit);
      return hit || net;
    })));
    return;
  }
  // Eigene Dateien: Cache zuerst
  if (url.origin === location.origin) {
    e.respondWith(caches.match(req).then(hit => hit || fetch(req)));
  }
});
