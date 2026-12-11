"""A 4–5. modulban felhasznált JSON ellenőrző tesztjei."""
import copy
import json
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from validate import DATA_PATH, validate_records  # noqa: E402

class CloudDataTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.records = json.loads(DATA_PATH.read_text(encoding="utf-8"))

    def test_ervenyes_adatok(self):
        self.assertEqual(validate_records(self.records), len(self.records))

    def test_legalabb_nyolc_ajandek(self):
        self.assertGreaterEqual(len(self.records), 8)

    def test_krampusz_ismeretlen_statuszt_tilt(self):
        broken = copy.deepcopy(self.records)
        broken[0]["status"] = "elveszett"
        with self.assertRaisesRegex(ValueError, "Ismeretlen állapot"):
            validate_records(broken)

    def test_duplikalt_azonosito_tiltasa(self):
        broken = copy.deepcopy(self.records)
        broken[1]["id"] = broken[0]["id"]
        with self.assertRaisesRegex(ValueError, "Duplikált"):
            validate_records(broken)

    def test_hianyzo_mezo_tiltasa(self):
        broken = copy.deepcopy(self.records)
        del broken[0]["felelos"]
        with self.assertRaisesRegex(ValueError, "hiányzó mezői"):
            validate_records(broken)

if __name__ == "__main__":
    unittest.main()
