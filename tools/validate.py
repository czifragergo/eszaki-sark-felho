#!/usr/bin/env python3
"""Ajándékgyár – a fiktív adatok ellenőrzése (önállóan is tesztelhető)."""
from __future__ import annotations
import datetime
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = ROOT / "site" / "data" / "ajandekok.json"
ALLOWED = {"erkezett", "csomagolas", "szanra_var", "uton", "kezbesitve"}
REQUIRED = {"id", "cel", "ajandek", "status", "frissitve", "felelos"}


def validate_records(records: object, minimum: int = 8) -> int:
    if not isinstance(records, list) or len(records) < minimum:
        raise ValueError(f"Legalább {minimum} ajándékból álló JSON-tömb szükséges.")
    seen = set()
    for index, record in enumerate(records, 1):
        if not isinstance(record, dict):
            raise ValueError(f"{index}. rekord nem objektum.")
        missing = REQUIRED - record.keys()
        if missing:
            raise ValueError(f"{index}. rekord hiányzó mezői: {sorted(missing)}")
        for key in REQUIRED:
            if not isinstance(record[key], str) or not record[key].strip():
                raise ValueError(f"{index}. rekord: {key} nem üres szöveg legyen.")
        if not re.fullmatch(r"AJ-2026-\d{3}", record["id"]):
            raise ValueError(f"{index}. rekord hibás azonosító: {record['id']}")
        if record["id"] in seen:
            raise ValueError(f"Duplikált azonosító: {record['id']}")
        seen.add(record["id"])
        if record["status"] not in ALLOWED:
            raise ValueError(f"Ismeretlen állapot: {record['status']}; megengedett: {sorted(ALLOWED)}")
        try:
            datetime.date.fromisoformat(record["frissitve"])
        except ValueError as exc:
            raise ValueError(f"Hibás ISO-dátum: {record['frissitve']}") from exc
        if len(record["cel"]) > 80 or len(record["ajandek"]) > 100:
            raise ValueError("Túl hosszú adatmező.")
    return len(records)


def main() -> int:
    try:
        records = json.loads(DATA_PATH.read_text(encoding="utf-8"))
        count = validate_records(records)
        print(f"OK: {count} rekord, egyedi azonosítók, érvényes státuszok és dátumok.")
        return 0
    except (OSError, ValueError, json.JSONDecodeError) as error:
        print("HIBA: " + str(error), file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
