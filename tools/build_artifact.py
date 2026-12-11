#!/usr/bin/env python3
"""Baut aus index.html ein vollständiges HTML-Dokument für die Claude-Version (build/artifact.html)."""
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
src = open(os.path.join(ROOT, 'index.html'), encoding='utf-8').read()
head, body = src.split('</style>\n', 1)
safe = ':root { padding-top: env(safe-area-inset-top, 0px); padding-bottom: env(safe-area-inset-bottom, 0px); }\n'
html = '<!DOCTYPE html>\n<html lang="de">\n<head>\n' + head + safe + '</style>\n</head>\n<body>\n' + body.strip() + '\n</body>\n</html>\n'
os.makedirs(os.path.join(ROOT, 'build'), exist_ok=True)
open(os.path.join(ROOT, 'build', 'artifact.html'), 'w', encoding='utf-8').write(html)
print('build/artifact.html gebaut')
