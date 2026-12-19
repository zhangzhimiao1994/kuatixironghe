# -*- coding: utf-8 -*-
import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def run_tool(script, *args):
    p = subprocess.run(
        [sys.executable, str(ROOT / "tools" / script), *args],
        cwd=str(ROOT), capture_output=True, text=True, encoding="utf-8", errors="replace",
    )
    return p.returncode, p.stdout, p.stderr


class TestDraw(unittest.TestCase):
    VECTORS = {
        "ziwei_main_stars": ["ziwei-05", "ziwei-07"],
        "liuren_month_generals": ["liuren-04", "liuren-09"],
        "qimen_eight_doors": ["qimen-door-02", "qimen-door-07"],
        "qimen_nine_stars": ["qimen-star-02", "qimen-star-03"],
        "horary_twelve_houses": ["horary-house-04", "horary-house-09"],
        "occult_planets": ["occult-planet-06", "occult-planet-05"],
        "occult_elements": ["occult-element-01", "occult-element-03"],
    }

    def test_vectors(self):
        for pool, expected in self.VECTORS.items():
            rc, out, err = run_tool("draw.py", "--pool", pool, "--n", "2", "--seed", "20261220", "--json")
            self.assertEqual(rc, 0, f"{pool}: {err}")
            data = json.loads(out)
            got = [d["card_id"] for d in data["result"]["draws"]]
            self.assertEqual(got, expected, pool)
            self.assertEqual(data["result"]["mode"], "symbolic_draw")
            self.assertTrue(data["warnings"])

    def test_deterministic_and_error(self):
        args = ("--pool", "ziwei_main_stars", "--n", "2", "--seed", "20261220", "--json")
        rc1, out1, _ = run_tool("draw.py", *args)
        rc2, out2, _ = run_tool("draw.py", *args)
        self.assertEqual((rc1, rc2), (0, 0))
        self.assertEqual(out1, out2)
        rc, out, _ = run_tool("draw.py", "--pool", "ziwei_main_stars", "--n", "99", "--seed", "1", "--json")
        self.assertEqual(rc, 2)
        self.assertIn("error", json.loads(out))


class TestHorary(unittest.TestCase):
    ARGS = (
        "--date", "1994-11-10", "--time", "07:30", "--tz", "8",
        "--lat", "28.4546", "--lon", "117.9686", "--place", "江西上饶", "--json",
    )

    def test_baseline(self):
        rc, out, err = run_tool("horary.py", *self.ARGS)
        self.assertEqual(rc, 0, err)
        data = json.loads(out)
        r = data["result"]
        self.assertAlmostEqual(r["asc"]["lon"], 240.0695, places=4)
        self.assertAlmostEqual(r["mc"]["lon"], 157.6903, places=4)
        wanted = {
            "太阳": 227.3390, "月亮": 313.8985, "水星": 207.9962,
            "金星": 212.6298, "火星": 141.5873, "木星": 231.3217, "土星": 338.1930,
        }
        got = {p["name"]: p["lon"] for p in r["planets"]}
        for name, lon in wanted.items():
            self.assertAlmostEqual(got[name], lon, places=3, msg=name)
        houses = {p["name"]: p["house"] for p in r["planets"]}
        self.assertEqual(houses["太阳"], 12)
        self.assertEqual(houses["月亮"], 3)
        self.assertEqual(houses["水星"], 11)
        self.assertEqual(houses["金星"], 12)
        self.assertEqual(houses["火星"], 9)
        self.assertEqual(houses["木星"], 12)
        self.assertEqual(houses["土星"], 4)
        self.assertEqual(len(r["houses"]), 12)
        self.assertTrue(any(a["a"] == "太阳" and a["b"] == "月亮" and a["type"] == "四分" for a in r["aspects"]))

    def test_repeat_and_missing(self):
        rc1, out1, _ = run_tool("horary.py", *self.ARGS)
        rc2, out2, _ = run_tool("horary.py", *self.ARGS)
        self.assertEqual((rc1, rc2), (0, 0))
        self.assertEqual(out1, out2)
        rc, out, _ = run_tool("horary.py", "--date", "1994-11-10", "--json")
        self.assertEqual(rc, 2)
        self.assertIn("error", json.loads(out))


if __name__ == "__main__":
    unittest.main()
