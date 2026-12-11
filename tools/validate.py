#!/usr/bin/env python3
"""Ajándékgyár: nyilvános, kitalált státuszadatok ellenőrzése."""
import json, pathlib, re, sys, datetime
path=pathlib.Path(__file__).resolve().parents[1]/"site"/"data"/"ajandekok.json"
allowed={"erkezett","csomagolas","szanra_var","uton","kezbesitve"}
try:
    arr=json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(arr,list) or len(arr)<6: raise ValueError("Legalább 6 ajándékból álló JSON-tömb szükséges.")
    seen=set()
    for i,x in enumerate(arr,1):
        if not isinstance(x,dict): raise ValueError(f"{i}. elem nem objektum")
        fields={"id","cel","ajandek","status","frissitve","felelos"}
        missing=fields-set(x)
        if missing: raise ValueError(f"{i}. elem hiányzó mezői: {sorted(missing)}")
        if any(not isinstance(x[k],str) or not x[k].strip() for k in fields): raise ValueError(f"{i}. elem: minden mező nem üres szöveg legyen")
        if not re.fullmatch(r"AJ-2026-\d{3}",x["id"]): raise ValueError(f"{i}. elem hibás azonosító: {x['id']}")
        if x["id"] in seen: raise ValueError(f"Duplikált azonosító: {x['id']}")
        seen.add(x["id"])
        if x["status"] not in allowed: raise ValueError(f"Ismeretlen állapot: {x['status']}; megengedett: {sorted(allowed)}")
        datetime.date.fromisoformat(x["frissitve"])
        if len(x["ajandek"])>100 or len(x["cel"])>80: raise ValueError("Túl hosszú adatmező")
    print(f"OK: {len(arr)} rekord, egyedi azonosítók, érvényes státuszok és dátumok.")
except (OSError,ValueError,json.JSONDecodeError) as e:
    print("HIBA: "+str(e),file=sys.stderr);sys.exit(1)
