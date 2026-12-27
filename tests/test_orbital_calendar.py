"""Check the visible calendar against the public snapshot and boundary dates."""

import datetime as dt
import json
from pathlib import Path
import re
import unittest
from urllib.parse import urlsplit
from xml.etree import ElementTree as ET

from scripts.fetch_contributions import build_data
from scripts.render_heatmap_svg import render

ROOT = Path(__file__).resolve().parents[1]
DATA = json.loads((ROOT / "data/contributions.json").read_text())


def sample(first, counts):
    rows = [
        {"date": (first + dt.timedelta(days=i)).isoformat(), "count": n, "level": 0}
        for i, n in enumerate(counts)
    ]
    return build_data(rows, dt.date.fromisoformat(rows[-1]["date"]))


def by_class(root, cls):
    return [node for node in root.iter() if node.get("class") == cls]


class OrbitalCalendarTests(unittest.TestCase):
    def test_public_data_and_weekly_totals(self):
        pic = ET.fromstring(render(DATA))
        cells = by_class(pic, "day")
        shown = [(n.get("data-date"), int(n.get("data-count"))) for n in cells]
        expected = [(r["date"], r["count"]) for r in DATA["days"]]
        self.assertEqual(shown, expected)
        beams = [
            int(n.get("data-total"))
            for n in pic.iter()
            if n.get("data-week") is not None
        ]
        self.assertEqual(sum(beams), DATA["total_contributions"])
        self.assertIn(f"{sum(beams):,}", pic[0].text)

    def test_bins_and_sunday_alignment(self):
        first = dt.date(2026, 12, 26)
        counts = [0, 1, 9, 10, 29, 30, 59, 60, 99, 100, 101]
        pic = ET.fromstring(render(sample(first, counts)))
        cells = by_class(pic, "day")
        self.assertEqual(
            [int(n.get("data-level")) for n in cells], [0, 1, 1, 2, 2, 3, 3, 4, 4, 5, 5]
        )
        self.assertGreater(float(cells[1][2].get("x")), float(cells[0][2].get("x")))
        self.assertLess(float(cells[1][2].get("y")), float(cells[0][2].get("y")))
        self.assertEqual(
            [
                int(n.get("data-total"))
                for n in pic.iter()
                if n.get("data-week") is not None
            ],
            [sum(counts[1:8]), sum(counts[8:])],
        )

    def test_full_and_partial_weeks_even_when_empty(self):
        for n in (365, 366, 371):
            pic = ET.fromstring(render(sample(dt.date(2026, 1, 1), [0] * n)))
            tiles = by_class(pic, "day")
            self.assertEqual(len(tiles), n)
            coords = {(float(t[2].get("x")), float(t[2].get("y"))) for t in tiles}
            self.assertEqual(len(coords), n)
            self.assertTrue(all(0 <= x < 1184 and 0 <= y < 522 for x, y in coords))
            self.assertFalse(any(t.get("data-week") for t in pic.iter()))

    def test_assets_are_self_contained_and_motion_aware(self):
        for source in [render(DATA), (ROOT / "assets/event-horizon.svg").read_text()]:
            pic = ET.fromstring(source)
            ids = [n.get("id") for n in pic.iter() if n.get("id")]
            self.assertEqual(len(set(ids)), len(ids))
            self.assertIn("prefers-reduced-motion", source)
            self.assertNotRegex(source, r'<script|href="(?!#)')
            for ref in re.findall(r'url\(#([\w-]+)\)|href="#([\w-]+)"', source):
                self.assertIn("".join(ref), ids)

    def test_profile_shows_only_header_and_calendar(self):
        md = (ROOT / "README.md").read_text()
        root = ET.fromstring(f"<root>{md}</root>")
        self.assertFalse("".join(root.itertext()).strip())
        self.assertEqual([n.tag for n in root], ["p", "p"])
        self.assertEqual([n.tag for p in root for n in p], ["img", "img"])
        images = root.findall("./p/img")
        paths = [urlsplit(img.attrib["src"]).path for img in images]
        self.assertEqual(paths, ["./assets/event-horizon.svg", "./contrib-heatmap.svg"])
        for path, img in zip(paths, images):
            self.assertTrue((ROOT / path).is_file(), path)
            self.assertTrue(img.get("alt", "").strip())
