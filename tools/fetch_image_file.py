#!/usr/bin/env python3
"""Lädt ein bestimmtes Commons-Foto für einen Ort und trägt die Lizenz in img/credits.json ein.

Aufruf:  python3 tools/fetch_image_file.py "Ort" "File:Dateiname.jpg"
"""
import html
import json
import os
import re
import subprocess
import sys
import unicodedata
import urllib.parse
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CP = os.path.join(ROOT, 'img', 'credits.json')
UA = {'User-Agent': 'FerienplanerApp/1.0 (image fetch for a personal travel planner)'}


def strip(s):
    return html.unescape(re.sub(r'<[^>]+>', '', s or '')).strip()


def slug(n):
    n = n.lower().replace('ü', 'ue').replace('ö', 'oe').replace('ä', 'ae')
    n = unicodedata.normalize('NFD', n).encode('ascii', 'ignore').decode()
    return re.sub(r'[^a-z0-9]+', '-', n).strip('-')


def main(city, title):
    p = {'action': 'query', 'format': 'json', 'titles': title, 'prop': 'imageinfo', 'iiprop': 'url|extmetadata', 'iiurlwidth': '960'}
    d = json.loads(urllib.request.urlopen(urllib.request.Request('https://commons.wikimedia.org/w/api.php?' + urllib.parse.urlencode(p), headers=UA)).read())
    ii = list(d['query']['pages'].values())[0]['imageinfo'][0]
    md = ii['extmetadata']
    lic = strip(md['LicenseShortName']['value'])
    if not re.search(r'CC|Public domain|PD', lic, re.I):
        sys.exit(f'Keine freie Lizenz: {lic}')
    fn = slug(city) + '.jpg'
    path = os.path.join(ROOT, 'img', fn)
    open(path, 'wb').write(urllib.request.urlopen(urllib.request.Request(ii['thumburl'], headers=UA)).read())
    subprocess.run(['sips', '-Z', '800', path], check=True, capture_output=True)
    c = json.load(open(CP, encoding='utf-8'))
    c[city] = {'file': 'img/' + fn, 'title': title, 'author': strip(md.get('Artist', {}).get('value', ''))[:80], 'license': lic,
               'licenseUrl': strip(md.get('LicenseUrl', {}).get('value', '')), 'source': ii['descriptionurl']}
    json.dump(c, open(CP, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(city, '|', title, '|', lic, '|', c[city]['author'])


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
