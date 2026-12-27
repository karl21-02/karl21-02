"""Check accessible artwork, profile links, and calendar coverage."""

import json
from pathlib import Path
import re
import unittest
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
                self.assertEqual(
                    pic.get("viewBox"), "0 0 400 208" if small else "0 0 800 184"
                )
                self.assertEqual(
                    [
                        int(p.get("data-count"))
                        for p in pic.findall(".//*[@data-count]")
                    ],
                    envelope(DATA),
                )
                self.assertIn("prefers-color-scheme:dark", svg)
                self.assertEqual("@keyframes" in svg, motion)
                self.assertNotRegex(svg, r'<script|href="(?!#)')
                ids = [n.get("id") for n in pic.iter() if n.get("id")]
                for ref in re.findall(r'url\(#([\w-]+)\)|href="#([\w-]+)"', svg):
                    self.assertIn("".join(ref), ids)
                self.assertLess(len(svg.encode()), 10000)

    def test_readme_is_one_linked_signature(self):
        root = ET.fromstring((ROOT / "README.md").read_text())
        self.assertFalse("".join(root.itertext()).strip())
        self.assertEqual(
            [n.tag for n in root.iter()],
            ["p", "a", "picture", "source", "source", "source", "img"],
        )
        self.assertEqual(root[0].get("href"), "https://www.pascal.ai.kr/")
        pic = root[0][0]
        self.assertIn("Junhee Kim", pic[-1].get("alt", ""))
        for node, suffix in zip(pic, ["-mobile-still", "-mobile", "-still", ""]):
            path = node.get("srcset") or node.get("src")
            self.assertEqual(path, f"./assets/signature{suffix}.svg")
            self.assertEqual("reduce" in node.get("media", ""), "still" in suffix)
            self.assertEqual("max-width" in node.get("media", ""), "mobile" in suffix)
            self.assertTrue((ROOT / path).is_file())
