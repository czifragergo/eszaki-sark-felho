#!/usr/bin/env python3
"""Egyszerű automatikus HTML-erőforrás és azonosító ellenőrzés."""
import pathlib,sys
root=pathlib.Path(__file__).resolve().parents[1]/"site"
html=(root/'index.html').read_text(encoding="utf-8")
for f in ["styles.css","app.js","data/ajandekok.json"]:
    if not (root/f).is_file():sys.exit(f"HIBA: hiányzik a(z) {f}")
for name in ['id="searchInput"','id="statusFilter"','id="tableBody"','id="totalCount"','id="deliveredCount"']:
    if name not in html:sys.exit(f"HIBA: hiányzik: {name}")
print("OK: a weblap fontos fájljai és DOM-azonosítói megtalálhatók.")
