"""Exercise the same one-image README and inputs used by the scheduled job."""

import json
from pathlib import Path
import re
import unittest
from xml.etree import ElementTree as ET

from scripts.render_forest import render

ROOT = Path(__file__).resolve().parents[1]
DATA = json.loads((ROOT / "data/contributions.json").read_text())


def sample(n, count=0):
    return {"days": [{"count": count} for _ in range(n)]}


class ForestTests(unittest.TestCase):
    def test_profile_displays_only_the_forest(self):
        root = ET.fromstring("<root>" + (ROOT / "README.md").read_text() + "</root>")
        self.assertEqual(
            [n.tag for n in root.iter()], ["root", "p", "picture", "source", "img"]
        )
        self.assertFalse("".join(root.itertext()).strip())
        fallback, img = root[0][0]
        self.assertEqual(fallback.get("media"), "(prefers-reduced-motion: reduce)")
        self.assertEqual(fallback.get("srcset"), "./assets/sky-forest-still.svg")
        self.assertTrue((ROOT / fallback.get("srcset")).is_file())
        still = render(DATA, animated=False)
        self.assertNotIn("@keyframes", still)
        self.assertNotIn("animation:", still)
        self.assertEqual(ET.fromstring(still).get("viewBox"), "0 0 1200 480")
        self.assertEqual(img.get("src"), "./assets/sky-forest.svg")
        self.assertTrue((ROOT / img.get("src")).is_file())
        self.assertTrue(img.get("alt", "").strip())

    def test_snapshot_and_all_daily_counts(self):
        svg = render(DATA)
        self.assertEqual(svg, render(DATA))
        pic = ET.fromstring(svg)
        by_day = sorted(
            (int(t.get("data-day")), int(t.get("data-count")))
            for t in pic.iter()
            if t.get("data-day") is not None
        )
        self.assertEqual(by_day, list(enumerate(d["count"] for d in DATA["days"])))
        self.assertEqual(sum(n for _, n in by_day), DATA["total_contributions"])

    def test_all_calendar_lengths_and_empty_slots(self):
        for size in range(365, 372):
            root = ET.fromstring(render(sample(size)))
            self.assertEqual(len(root.findall(".//*[@data-day]")), size)
            self.assertFalse(
                any(re.fullmatch(r"#ff-t[0-5]", n.get("href", "")) for n in root.iter())
            )
        for n in (364, 372):
            with self.assertRaises(ValueError):
                render(sample(n))
        with self.assertRaises(ValueError):
            render(sample(365, -1))

    def test_activity_changes_real_geometry(self):
        sample_days = sample(365)
        empty = render(sample_days)
        sample_days["days"][143]["count"] = 268
        busy = render(sample_days)
        day = ".//*[@data-day='143']"
        self.assertNotEqual(
            ET.fromstring(empty).find(day).get("transform"),
            ET.fromstring(busy).find(day).get("transform"),
        )
        self.assertRegex(busy, r'href="#ff-t[0-5]"')

    def test_motion_and_internal_references(self):
        svg = render(DATA)
        root = ET.fromstring(svg)
        self.assertEqual(root.get("viewBox"), "0 0 1200 480")
        self.assertIn("prefers-reduced-motion:reduce", svg)
        self.assertNotRegex(svg, r'<script|href="(?!#)')
        ids = [n.get("id") for n in root.iter() if n.get("id")]
        self.assertEqual(len(ids), len(set(ids)))
        for ref in re.findall(r'url\(#([\w-]+)\)|href="#([\w-]+)"', svg):
            self.assertIn("".join(ref), ids)
        self.assertEqual(len(root.findall(".//*[@class='ff-blade']")), 2)
        for cls in ("ff-water", "ff-cloud", "ff-wing", "ff-wisp"):
            self.assertTrue(root.findall(f".//*[@class='{cls}']"))
