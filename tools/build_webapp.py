#!/usr/bin/env python3
"""Baut aus index.html die eigenständige, installierbare Web-App im Ordner webapp/.

Aufruf (im Projektordner):  python3 tools/build_webapp.py
Ergebnis: webapp/ mit index.html, manifest.webmanifest, sw.js, Icons und Fotos.
Der Ordner kann auf jeden statischen Webhoster (HTTPS) hochgeladen werden.
"""
import hashlib
import json
import os
import shutil
import subprocess
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'webapp')
THEME = '#2a1a3b'


def render_icons(dst):
    """App-Icons aus assets/icon.svg rendern (macOS: qlmanage + sips)."""
    svg = os.path.join(ROOT, 'assets', 'icon.svg')
    with tempfile.TemporaryDirectory() as tmp:
        subprocess.run(['qlmanage', '-t', '-s', '512', '-o', tmp, svg], check=True, capture_output=True)
        big = os.path.join(tmp, 'icon.svg.png')
        for name, size in [('icon-512.png', 512), ('icon-192.png', 192), ('apple-touch-icon.png', 180), ('favicon-32.png', 32)]:
            target = os.path.join(dst, name)
            shutil.copy(big, target)
            if size != 512:
                subprocess.run(['sips', '-z', str(size), str(size), target], check=True, capture_output=True)


def main():
    src = open(os.path.join(ROOT, 'index.html'), encoding='utf-8').read()
    head, body = src.split('</style>\n', 1)
    pwa_head = f'''<link rel="manifest" href="manifest.webmanifest">
<meta name="theme-color" content="{THEME}">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">
<meta name="apple-mobile-web-app-title" content="Ferienplaner">
<meta name="description" content="Ferien planen: Ziel, Reiseart, Anreise und Wünsche – mit Tagesplan und Links zu Booking.com, GetYourGuide, Uber und mehr.">
<style>
/* Installierte App: Inhalt unter Statusleiste/Notch freihalten, Band dahinter einfärben */
:root {{ padding-top: env(safe-area-inset-top, 0px); }}
body::before {{ content: ""; position: fixed; inset: 0 0 auto; height: env(safe-area-inset-top, 0px); background: {THEME}; z-index: 30; }}
</style>
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<link rel="icon" type="image/png" sizes="32x32" href="favicon-32.png">
'''
    html = ('<!doctype html>\n<html lang="de">\n<head>\n' + head + '</style>\n' + pwa_head +
            '</head>\n<body>\n' + body.strip() + '\n</body>\n</html>\n')

    if os.path.isdir(OUT):
        shutil.rmtree(OUT)
    os.makedirs(OUT)
    open(os.path.join(OUT, 'index.html'), 'w', encoding='utf-8').write(html)
    shutil.copytree(os.path.join(ROOT, 'img'), os.path.join(OUT, 'img'))
    shutil.copytree(os.path.join(ROOT, 'vendor'), os.path.join(OUT, 'vendor'))
    render_icons(OUT)

    manifest = {
        'name': 'Ferienplaner', 'short_name': 'Ferienplaner', 'lang': 'de',
        'description': 'Ferien Schritt für Schritt planen – Reiseziel, Anreise, Unterkunft und Programm.',
        'start_url': './', 'scope': './', 'display': 'standalone', 'orientation': 'portrait',
        'background_color': THEME, 'theme_color': THEME,
        'icons': [
            {'src': 'icon-192.png', 'sizes': '192x192', 'type': 'image/png', 'purpose': 'any'},
            {'src': 'icon-512.png', 'sizes': '512x512', 'type': 'image/png', 'purpose': 'any'},
            {'src': 'icon-512.png', 'sizes': '512x512', 'type': 'image/png', 'purpose': 'maskable'},
        ],
    }
    json.dump(manifest, open(os.path.join(OUT, 'manifest.webmanifest'), 'w', encoding='utf-8'), ensure_ascii=False, indent=2)

    files = ['./', 'index.html', 'manifest.webmanifest', 'icon-192.png', 'icon-512.png', 'apple-touch-icon.png', 'favicon-32.png', 'vendor/jspdf.umd.min.js']
    files += ['img/' + f for f in sorted(os.listdir(os.path.join(OUT, 'img'))) if f.endswith('.jpg')]
    version = hashlib.sha1(html.encode('utf-8')).hexdigest()[:10]
    sw = f'''// Service Worker: App offline verfügbar machen. Version ändert sich bei jedem Build.
const CACHE = 'ferienplaner-{version}';
const FONT_CACHE = 'ferienplaner-fonts';
const PRECACHE = {json.dumps(files)};

self.addEventListener('install', e => {{
  e.waitUntil(caches.open(CACHE).then(c => c.addAll(PRECACHE)).then(() => self.skipWaiting()));
}});
self.addEventListener('activate', e => {{
  e.waitUntil(caches.keys().then(keys => Promise.all(keys.filter(k => k !== CACHE && k !== FONT_CACHE).map(k => caches.delete(k)))).then(() => self.clients.claim()));
}});
self.addEventListener('fetch', e => {{
  const req = e.request;
  if (req.method !== 'GET') return;
  const url = new URL(req.url);
  // Seite: zuerst Netz (für Updates), sonst Cache
  if (req.mode === 'navigate') {{
    e.respondWith(fetch(req).then(r => {{ const copy = r.clone(); caches.open(CACHE).then(c => c.put('index.html', copy)); return r; }})
      .catch(() => caches.match('index.html')));
    return;
  }}
  // Schriften von Google Fonts: Cache, im Hintergrund auffrischen
  if (url.hostname === 'fonts.googleapis.com' || url.hostname === 'fonts.gstatic.com') {{
    e.respondWith(caches.open(FONT_CACHE).then(c => c.match(req).then(hit => {{
      const net = fetch(req).then(r => {{ c.put(req, r.clone()); return r; }}).catch(() => hit);
      return hit || net;
    }})));
    return;
  }}
  // Eigene Dateien: Cache zuerst
  if (url.origin === location.origin) {{
    e.respondWith(caches.match(req).then(hit => hit || fetch(req)));
  }}
}});
'''
    open(os.path.join(OUT, 'sw.js'), 'w', encoding='utf-8').write(sw)
    print(f'webapp/ gebaut (Version {version}, {len(files)} Dateien im Offline-Cache)')


if __name__ == '__main__':
    main()
