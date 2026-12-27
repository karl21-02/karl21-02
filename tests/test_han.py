"""Check the published README, the daily window mapping and the animation."""

import json
from pathlib import Path
import re
import unittest
from xml.etree import ElementTree as ET

from scripts.render_han import render

ROOT = Path(__file__).resolve().parents[1]
DATA = json.loads((ROOT / "data/contributions.json").read_text())


class HanRiverTests(unittest.TestCase):
    def test_profile_displays_only_one_skyline(self):
        root = ET.fromstring("<root>" + (ROOT / "README.md").read_text() + "</root>")
        self.assertEqual(
            [n.tag for n in root.iter()], ["root", "p", "picture", "source", "img"]
        )
        self.assertFalse("".join(root.itertext()).strip())
        fallback, img = root[0][0]
        self.assertEqual(fallback.get("media"), "(prefers-reduced-motion: reduce)")
        self.assertEqual(fallback.get("srcset"), "./assets/han-river-still.svg")
        self.assertTrue((ROOT / fallback.get("srcset")).is_file())
        still = render(DATA, animated=False)
        self.assertNotIn("@keyframes", still)
        self.assertNotIn("animation:", still)
        self.assertEqual(ET.fromstring(still).get("viewBox"), "0 0 1600 720")
        self.assertEqual(img.get("src"), "./assets/han-river.svg")
        self.assertTrue((ROOT / img.get("src")).is_file())
        self.assertTrue(img.get("alt", "").strip())

    def test_window_per_recorded_day(self):
        for data in (DATA, {"days": [{"count": i} for i in range(371)]}):
            svg = render(data)
            self.assertEqual(svg, render(data))
            pic = ET.fromstring(svg)
            panes = pic.findall(".//*[@data-day]")
            self.assertEqual(
                [int(p.get("data-day")) for p in panes], list(range(len(data["days"])))
            )
            self.assertEqual(
                [int(p.get("data-count")) for p in panes],
                [d["count"] for d in data["days"]],
            )
            self.assertEqual(len(set(p.get("d") for p in panes)), len(panes))

    def test_lights_follow_activity_not_randomness(self):
        rows = [{"count": n} for n in [0, 1, 6, 16, 35, 75] + [0] * 359]
        pic = ET.fromstring(render({"days": rows}))
        panes = pic.findall(".//*[@data-day]")
        self.assertEqual(len(set(p.get("fill") for p in panes[:6])), 6)
        self.assertTrue(all(p.get("fill") == panes[0].get("fill") for p in panes[6:]))
        for counts in ([0] * 364, [0] * 372, [-1] * 365):
            with self.assertRaises(ValueError):
                render({"days": [{"count": n} for n in counts]})

    def test_both_assets_are_standalone_and_addressable(self):
        for animated in (True, False):
            svg = render(DATA, animated=animated)
            pic = ET.fromstring(svg)
            self.assertEqual(pic.get("viewBox"), "0 0 1600 720")
            self.assertLess(len(svg.encode()), 800000)
            self.assertNotRegex(svg, r'<script|href="(?!#)')
            ids = [n.get("id") for n in pic.iter() if n.get("id")]
            self.assertEqual(len(set(ids)), len(ids))
            for ref in re.findall(r'url\(#([\w-]+)\)|href="#([\w-]+)"', svg):
                self.assertIn("".join(ref), ids)
            for name in ("east", "west", "scatter", "dusk", "sunfall", "lamps", "pan"):
                self.assertEqual("@keyframes " + name in svg, animated)
