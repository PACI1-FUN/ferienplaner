#!/usr/bin/env python3
"""Lädt frei lizenzierte Ortsfotos von Wikimedia Commons nach img/ und ergänzt img/credits.json.

Aufruf:  python3 tools/fetch_images.py "Ort=Suchbegriff" ["Ort=Suchbegriff" ...]
Orte, die schon in credits.json stehen, werden übersprungen. Bevorzugt werden
„Quality images“ im Querformat (Seitenverhältnis 1,25–2), nur CC/PD-Lizenzen.
"""
import html
import json
import os
import re
import subprocess
import sys
import time
import unicodedata
import urllib.error
import urllib.parse
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IMG = os.path.join(ROOT, 'img')
CP = os.path.join(IMG, 'credits.json')
UA = {'User-Agent': 'FerienplanerApp/1.0 (image fetch for a personal travel planner)'}


def get(url):
    for i in range(6):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30) as r:
                return r.read()
        except urllib.error.HTTPError as e:
            if e.code != 429:
                raise
            time.sleep(15 * (i + 1))
    raise RuntimeError('rate limited')


def strip(s):
    return html.unescape(re.sub(r'<[^>]+>', '', s or '')).strip()


def slug(n):
    n = n.lower().replace('ü', 'ue').replace('ö', 'oe').replace('ä', 'ae')
    n = unicodedata.normalize('NFD', n).encode('ascii', 'ignore').decode()
    return re.sub(r'[^a-z0-9]+', '-', n).strip('-')


def pick(query):
    for extra in [' incategory:"Quality_images"', '']:
        p = {'action': 'query', 'format': 'json', 'generator': 'search', 'gsrsearch': query + ' filetype:bitmap' + extra,
             'gsrnamespace': '6', 'gsrlimit': '15', 'prop': 'imageinfo', 'iiprop': 'url|extmetadata|size|mime', 'iiurlwidth': '960'}
        d = json.loads(get('https://commons.wikimedia.org/w/api.php?' + urllib.parse.urlencode(p)))
        pages = sorted((d.get('query', {}).get('pages', {}) or {}).values(), key=lambda x: x.get('index', 99))
        for pg in pages:
            ii = (pg.get('imageinfo') or [{}])[0]
            md = ii.get('extmetadata', {})
            lic = strip(md.get('LicenseShortName', {}).get('value', ''))
            w, h = ii.get('width') or 0, ii.get('height') or 1
            if ii.get('mime') != 'image/jpeg' or w < 1200 or not (1.25 <= w / h <= 2):
                continue
            if not re.search(r'CC|Public domain|PD|CC0', lic, re.I):
                continue
            return pg, ii, md, lic
    return None


def main():
    credits = json.load(open(CP, encoding='utf-8')) if os.path.exists(CP) else {}
    for arg in sys.argv[1:]:
        city, query = arg.split('=', 1)
        if city in credits:
            continue
        found = pick(query)
        if not found:
            print('KEIN BILD', city, flush=True)
            continue
        pg, ii, md, lic = found
        fn = slug(city) + '.jpg'
        path = os.path.join(IMG, fn)
        open(path, 'wb').write(get(ii['thumburl']))
        subprocess.run(['sips', '-Z', '800', path], check=True, capture_output=True)
        credits[city] = {'file': 'img/' + fn, 'title': pg['title'], 'author': strip(md.get('Artist', {}).get('value', ''))[:80],
                         'license': lic, 'licenseUrl': strip(md.get('LicenseUrl', {}).get('value', '')), 'source': ii['descriptionurl']}
        json.dump(credits, open(CP, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        print(city, '|', pg['title'], '|', lic, '|', credits[city]['author'], flush=True)
        time.sleep(3)


if __name__ == '__main__':
    main()
