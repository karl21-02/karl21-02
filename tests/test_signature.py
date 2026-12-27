"""Check accessible artwork, profile links, and calendar coverage."""

import json
from pathlib import Path
import re
import unittest
from urllib.parse import urlsplit
from xml.etree import ElementTree as ET

from scripts.render_signature import envelope, render

ROOT = Path(__file__).resolve().parents[1]
DATA = json.loads((ROOT / "data/contributions.json").read_text())


class SignatureTests(unittest.TestCase):
    def test_weekly_splits_and_last_partial_week(self):
        for size in range(365, 372):
            counts = list(range(size))
            data = {"days": [{"count": n} for n in counts]}
            got = envelope(data)
            self.assertEqual(got[:4], [3, 18, 24, 46])
            self.assertEqual(len(got), 105 + int(size > 367))
            self.assertEqual(sum(got), sum(counts))
        for values in ([0] * 364, [0] * 372, [-1] * 365):
            with self.assertRaises(ValueError):
                envelope({"days": [{"count": n} for n in values]})
        blank = render({"days": [{"count": 0}] * 365})
        self.assertNotIn("nan", blank.lower())

    def test_all_four_renderings(self):
        for small in (False, True):
            for motion in (True, False):
                svg = render(DATA, small=small, animated=motion)
                pic = ET.fromstring(svg)
                self.assertEqual(pic.find(".//{*}text").text, "Mike Kim")
                self.assertTrue(pic.get("aria-label", "").startswith("Mike Kim · "))
                self.assertEqual(
                    pic.get("viewBox"), "0 0 400 224" if small else "0 0 800 204"
                )
                self.assertEqual(pic[0].get("fill"), "#ffffff")
                self.assertEqual(pic[0].get("width"), "100%")
                self.assertEqual(pic[0].get("height"), "100%")
                self.assertNotIn("prefers-color-scheme", svg)
                for tone in re.findall(r"#[0-9a-f]{6}", svg):
                    self.assertEqual(tone[1:3], tone[3:5])
                    self.assertEqual(tone[3:5], tone[5:])
                wave = pic.find(".//*[@data-envelope]")
                self.assertEqual(
                    [int(n) for n in wave.get("data-envelope").split()], envelope(DATA)
                )
                self.assertEqual(len(wave), 16 if small else 22)
                for path in wave:
                    self.assertEqual(len(path), int(motion))
                    if motion:
                        values = path[0].get("values").split(";")
                        self.assertEqual(values[0], values[-1])
                        self.assertEqual(values[0], path.get("d"))
                        self.assertGreater(len(set(values)), 3)
                        self.assertEqual(path[0].get("repeatCount"), "indefinite")
                        self.assertEqual(path[0].get("dur"), "12s")
                self.assertNotRegex(svg, r'<script|href="(?!#)')
                ids = [n.get("id") for n in pic.iter() if n.get("id")]
                for ref in re.findall(r'url\(#([\w-]+)\)|href="#([\w-]+)"', svg):
                    self.assertIn("".join(ref), ids)
                self.assertLess(len(svg.encode()), 125000 if motion else 15000)

    def test_different_activity_changes_the_visible_contours(self):
        def first_curve(day):
            rows = [{"count": 0} for _ in range(365)]
            rows[day]["count"] = 100
            svg = ET.fromstring(render({"days": rows}, animated=False))
            return svg.find(".//*[@data-envelope]")[0].get("d")

        self.assertNotEqual(first_curve(85), first_curve(260))

    def test_readme_is_one_linked_signature(self):
        root = ET.fromstring((ROOT / "README.md").read_text())
        self.assertFalse("".join(root.itertext()).strip())
        self.assertEqual(
            [n.tag for n in root.iter()],
            ["p", "a", "picture", "source", "source", "source", "img"],
        )
        self.assertEqual(root[0].get("href"), "https://www.pascal.ai.kr/")
        pic = root[0][0]
        self.assertIn("Mike Kim", pic[-1].get("alt", ""))
        for node, suffix in zip(pic, ["-mobile-still", "-mobile", "-still", ""]):
            path = urlsplit(node.get("srcset") or node.get("src")).path
            self.assertEqual(path, f"./assets/monochrome{suffix}.svg")
            self.assertEqual("reduce" in node.get("media", ""), "still" in suffix)
            self.assertEqual("max-width" in node.get("media", ""), "mobile" in suffix)
            self.assertTrue((ROOT / path).is_file())
