"""Scattered backlit summer clouds. The two banks face the center of the sky."""

from random import Random


def clouds() -> str:
    out = []
    add = out.append
    rng = Random(43116)
    rf = rng.uniform

    def color(c):
        return "url(#sk-" + c[1:] + ")" if c.startswith("@") else "#" + c

    def path(c, d, a=1):
        opacity = f' opacity="{a}"' if a != 1 else ""
        add(f'<path fill="{color(c)}"{opacity} d="{d}"/>')

    def gradient(name, stops):
        add(f'<linearGradient id="sk-{name}" x1="0" x2=".22" y1="0" y2="1">')
        for t, c in stops:
            add(f'<stop offset="{t}" stop-color="#{c}"/>')
        add("</linearGradient>")

    add("<defs>")
    gradient("rim", [(0, "ffb993"), (0.27, "ffe495"), (0.6, "ffd58d"), (1, "ffb26f")])
    gradient("lit", [(0, "ff8396"), (0.27, "ffa476"), (0.5, "ffb373"), (1, "ffe697")])
    gradient("rose", [(0, "c1528f"), (0.3, "fa7885"), (0.69, "ff966e"), (1, "ffd198")])
    gradient(
        "shade", [(0, "603f90"), (0.29, "9e4c98"), (0.65, "e56b93"), (1, "ffbb85")]
    )
    gradient("deep", [(0, "493983"), (0.48, "804189"), (0.71, "aa5191"), (1, "df6b94")])
    gradient("high", [(0, "47347e"), (0.58, "774797"), (1, "c6659e")])
    add("</defs>")

    def crest(pts, rel=0.43):
        # Each pair marks a notch between billows. Vary radii and break large arcs.
        x, y = pts[0]
        d = f"M{x} {y}"
        for u, v in pts[1:]:
            dx, dy = u - x, v - y
            amp = rel * rf(0.44, 1.12)
            a, b = rf(-0.04, 0.36), rf(0.54, 1.08)
            c = amp * rf(0.76, 1.36)
            d += f"C{round(x + dx * a + dy * amp)} {round(y + dy * a - dx * amp)} {round(x + dx * b + dy * c)} {round(y + dy * b - dx * c)} {u} {v}"
            x, y = u, v
        return (
            d
            + f"q13 -4 21 4q2 -4 7 -1q19 -2 27 15q17 -4 23 3q41 -10 67 7q13 -1 17 14q38 -3 56 19l91 45V436H{pts[0][0]}Z"
        )

    def bank(pts, colors, shift=1, strength=0.43, a=1):
        for c, dx, dy, rough in colors:
            shadow = []
            for x, y in pts:
                f = rf(0.56, 1.38)
                shadow.append((round(x - dx * shift * f), round(y + dy * shift * f)))
            seed = rng.getstate()
            rng.seed(3145 + len(pts))
            contour = crest(shadow, rel=strength)
            rng.setstate(seed)
            path(c, contour, a * rough)

    def wisp(x, y, w, h, c, a):
        def p(i, j):
            return f"{round(x + i * w)} {round(y + j * h)}"

        d = "M" + p(0, 0.08)
        for i, j, k, end_y in [
            (0.15, -0.02, 0.24, -0.29),
            (0.28, -0.18, 0.4, -0.44),
            (0.43, -0.65, 0.53, -0.92),
            (0.62, -1, 0.68, -0.55),
            (0.81, -0.47, 1.13, -0.54),
            (0.76, -0.18, 0.62, -0.26),
            (0.68, -0.16, 0.84, -0.15),
            (0.54, 0.04, 0.47, 0.05),
            (0.3, 0.14, 0, 0.08),
        ]:
            d += f"Q{p(i, j)} {p(k, end_y)}"
        path(c, d, a)

    def fragments(x, y, w, n, dy, c, a):
        d = ""
        for _ in range(n):
            px, py = round(rf(x, x + w)), round(y + rf(-dy, dy))
            length = rng.randint(3, 25)
            rise = rng.randint(-3, 1)
            d += f"M{px} {py}q{length // 3} {rise - 2} {length} {rise}l-{2 * length // 3} 2Z"
        path(c, d, a)

    def threads(x, y, w, h, c, a):
        d = ""
        for _ in range(16):
            px, py = round(rf(x, x + w)), round(y + rf(-h, h))
            length = rng.randint(8, 76)
            d += f"M{px} {py}l{length} -1h{length // 2}l-{length} {rng.randint(1, 3)}Z"
        path(c, d, a)

    # Parallel cirrus streaks disappearing over the river.
    for x, y, w, h in [
        (290, 181, 240, 5),
        (409, 222, 230, 5),
        (444, 237, 155, 3),
        (571, 318, 208, 6),
        (935, 116, 127, 4),
        (921, 170, 272, 10),
        (733, 216, 235, 7),
        (878, 189, 144, 4),
        (734, 245, 197, 5),
        (359, 103, 231, 3),
        (865, 77, 228, 4),
    ]:
        wisp(x, y, w, h, "ffaf94" if y < 170 else "ffdfa0", 0.57)
        wisp(x - 42, y - 2, w * 0.82, h * 0.62, "ff8294", 0.45)
    fragments(300, 103, 245, 9, 8, "ffacca", 0.72)
    fragments(910, 145, 260, 13, 14, "ffbfab", 0.55)
    threads(438, 244, 100, 6, "ffdf90", 0.58)
    threads(730, 220, 190, 6, "ffd68d", 0.63)
    threads(578, 310, 177, 6, "fff6b4", 0.65)
    distant = [("@rim", 0, 0, 0.88), ("@lit", 3, 2, 0.75), ("@rose", 16, 11, 0.8)]
    glow = [
        ("@rim", 0, 0, 1),
        ("@lit", 4, 2, 1),
        ("@rose", 12, 7, 1),
        ("@shade", 24, 15, 0.97),
    ]
    near = [
        ("@lit", 0, 0, 1),
        ("@rose", 6, 3, 1),
        ("@shade", 15, 7, 1),
        ("@deep", 24, 14, 0.8),
    ]

    # A lower chain of sun-facing clouds.
    bank(
        [
            (-90, 230),
            (129, 180),
            (232, 200),
            (267, 175),
            (281, 187),
            (325, 176),
            (348, 196),
            (389, 190),
            (396, 193),
            (414, 208),
            (425, 206),
            (453, 222),
            (459, 236),
            (473, 231),
            (477, 232),
            (496, 242),
            (528, 250),
            (538, 263),
            (544, 265),
            (556, 268),
            (567, 272),
            (572, 283),
            (618, 299),
            (633, 310),
            (672, 316),
        ],
        distant,
        0.72,
    )
    add('<g transform="translate(1600 0) scale(-1 1)">')
    bank(
        [
            (-115, 208),
            (134, 134),
            (236, 151),
            (300, 173),
            (366, 183),
            (433, 177),
            (485, 199),
            (562, 207),
            (566, 215),
            (581, 208),
            (605, 213),
            (614, 224),
            (646, 220),
            (650, 223),
            (658, 221),
            (681, 233),
            (690, 248),
            (695, 250),
            (712, 248),
            (759, 259),
            (761, 266),
            (770, 264),
            (781, 269),
            (795, 271),
            (801, 278),
            (828, 281),
            (842, 295),
            (867, 296),
            (904, 323),
        ],
        distant,
        0.82,
    )
    add("</g>")

    # Tall towers of warm reflected light and violet shade.
    bank(
        [
            (-90, 103),
            (-16, 102),
            (39, 121),
            (43, 109),
            (79, 99),
            (81, 79),
            (94, 74),
            (103, 70),
            (120, 43),
            (147, 44),
            (153, 45),
            (196, 58),
            (203, 60),
            (217, 81),
            (222, 87),
            (223, 95),
            (240, 113),
            (237, 119),
            (247, 127),
            (251, 131),
            (270, 131),
            (288, 146),
            (289, 150),
            (293, 162),
            (310, 171),
            (329, 188),
            (327, 193),
            (342, 196),
            (346, 212),
            (358, 210),
            (378, 213),
            (390, 222),
            (390, 230),
            (414, 224),
            (421, 228),
            (433, 228),
            (448, 247),
            (455, 249),
            (462, 261),
            (474, 260),
            (497, 271),
            (503, 276),
            (526, 274),
            (530, 279),
            (551, 286),
            (581, 310),
        ],
        glow,
        1.1,
    )
    bank(
        [
            (-115, 74),
            (-28, 64),
            (16, 79),
            (47, 102),
            (51, 118),
            (67, 123),
            (70, 135),
            (77, 141),
            (113, 130),
            (132, 146),
            (153, 147),
            (174, 168),
            (170, 177),
            (174, 188),
            (196, 181),
            (211, 184),
            (228, 180),
            (249, 195),
            (252, 205),
            (274, 216),
            (283, 230),
            (285, 237),
            (301, 242),
            (314, 259),
            (318, 262),
            (340, 256),
            (345, 259),
            (359, 261),
            (369, 276),
            (379, 273),
            (404, 274),
            (413, 279),
            (440, 296),
            (458, 304),
            (501, 326),
        ],
        near,
        0.9,
    )
    add('<g transform="translate(1600 0) scale(-1 1)">')
    bank(
        [
            (-110, 107),
            (8, 114),
            (33, 131),
            (64, 113),
            (77, 128),
            (115, 118),
            (146, 124),
            (152, 100),
            (166, 96),
            (174, 82),
            (184, 83),
            (211, 59),
            (234, 67),
            (247, 63),
            (276, 86),
            (283, 89),
            (286, 98),
            (301, 119),
            (297, 130),
            (314, 133),
            (322, 158),
            (332, 151),
            (342, 151),
            (351, 149),
            (374, 162),
            (381, 182),
            (386, 193),
            (401, 192),
            (422, 201),
            (432, 211),
            (445, 213),
            (447, 223),
            (456, 221),
            (493, 236),
            (499, 246),
            (508, 243),
            (541, 245),
            (557, 250),
            (563, 258),
            (572, 256),
            (590, 256),
            (608, 268),
            (614, 266),
            (635, 280),
            (681, 298),
            (700, 311),
            (740, 318),
            (769, 330),
        ],
        glow,
        1.25,
    )
    bank(
        [
            (-92, 24),
            (-5, 25),
            (46, 53),
            (55, 58),
            (75, 90),
            (75, 101),
            (111, 96),
            (117, 100),
            (124, 101),
            (139, 119),
            (144, 147),
            (154, 144),
            (172, 153),
            (180, 167),
            (200, 165),
            (211, 170),
            (240, 185),
            (242, 198),
            (259, 196),
            (267, 203),
            (269, 221),
            (287, 227),
            (310, 216),
            (312, 221),
            (349, 210),
            (372, 217),
            (390, 230),
            (395, 241),
            (417, 246),
            (426, 260),
            (450, 258),
            (468, 270),
            (502, 271),
            (536, 285),
            (541, 290),
            (563, 286),
            (588, 295),
            (601, 306),
            (632, 314),
            (675, 324),
        ],
        near,
        1.25,
    )
    add("</g>")

    # Narrow lit scallops inside the towers soften the sweep of the large shadows.
    def curls(x, y, w, col, alpha):
        add(
            f'<g transform="translate({x} {y}) scale({round(w / 100, 2)})" opacity="{alpha}">'
        )
        path(
            col,
            "M-2 12Q10-4 27-2Q28-11 40-10Q47-19 60-10Q71-13 73-6Q89-6 92 8Q97 7 105 17Q91 11 80 12Q80 4 70 6Q54 1 48 7Q42-5 31 2Q17 1 -2 12Z",
        )
        path(
            col,
            "M-19 16Q-4 3 2 10ZM65-14Q72-15 78-8Q72-12 65-14ZM92 4Q99 2 102 9ZM35 3Q42 0 43 4Z",
        )
        add("</g>")

    def details(side):
        # Coloured crests around subsidiary puffs.
        if side:
            add('<g transform="translate(1600 0) scale(-1 1)">')
            highlights = [
                (145, 127, 83),
                (205, 98, 66),
                (181, 72, 54),
                (234, 126, 42),
                (312, 178, 46),
                (250, 169, 76),
                (309, 209, 57),
                (216, 154, 98),
                (18, 85, 84),
                (43, 130, 65),
                (131, 170, 38),
                (173, 196, 54),
                (226, 232, 70),
                (314, 244, 49),
                (490, 256, 36),
                (552, 211, 80),
            ]
        else:
            highlights = [
                (65, 89, 71),
                (132, 72, 43),
                (92, 122, 81),
                (133, 133, 79),
                (149, 100, 67),
                (187, 152, 41),
                (237, 163, 30),
                (297, 194, 53),
                (8, 142, 85),
                (67, 148, 43),
                (100, 178, 84),
                (116, 214, 44),
                (182, 211, 65),
                (240, 245, 80),
                (310, 279, 109),
                (414, 246, 51),
            ]
        for i, (x, y, w) in enumerate(highlights):
            c = "ffc594" if y > 160 else "ffb19a"
            curls(x, y, w, c, round(rf(0.09, 0.32), 2))
            fragments(x + int(0.6 * w), y - 4, w // 2, 3, 8, "ffbf92", 0.28)
        if side:
            add("</g>")

    details(False)
    details(True)
    # Low shelves of cloud tie the banks together.
    for side in [0, 1]:
        if side:
            add('<g transform="translate(1600 0) scale(-1 1)">')
        offset = 15 * side
        for x, y, w, h in [
            (0, 87, 200, 7),
            (37, 110, 259, 3),
            (80, 138, 150, 6),
            (75, 165, 300, 6),
            (203, 183, 192, 4),
            (182, 195, 272, 11),
            (18, 225, 235, 3),
            (133, 239, 260, 9),
            (324, 266, 180, 4),
            (206, 286, 329, 8),
            (401, 298, 160, 13),
        ]:
            x += int(rf(-55, 8)) + offset
            y += int(rf(-13, 13)) + offset // 2
            c = "ffb89c" if y < 180 else "ffe198"
            wisp(x, y, w, h, c, 0.29)
            wisp(x - 18, y + 2, round(w * 0.87), h * 0.83, "ba4489", 0.33)
            fragments(x + int(w * 0.6), y, w // 3, 5, 5, c, 0.44)
        for x, y, w, h in [
            (-70, 176, 130, 5),
            (-40, 267, 290, 8),
            (193, 299, 151, 4),
            (38, 142, 62, 3),
        ]:
            threads(x + offset * 3, y + offset, w, h, "ff8e93", 0.5)
        add("</g>" if side else "")
    fragments(305, 150, 118, 14, 19, "ffb089", 0.68)
    fragments(870, 182, 119, 10, 14, "ffdb9c", 0.78)
    fragments(1266, 85, 80, 8, 13, "ffc797", 0.72)
    fragments(226, 112, 120, 8, 10, "ffba98", 0.6)
    # Haze catching the last light at the bases of the banks.
    for x, y, w, h in [
        (309, 315, 328, 5),
        (447, 331, 458, 10),
        (729, 302, 238, 8),
        (793, 327, 343, 7),
        (956, 286, 468, 7),
        (284, 348, 750, 8),
        (348, 364, 733, 26),
        (740, 336, 492, 4),
        (512, 306, 131, 3),
    ]:
        wisp(x, y, w, h, "ffb388", 0.59)
        wisp(x + 21, y + 1, w * 0.92, h * 0.51, "ffe695", 0.74)
    for x, y, w in [
        (494, 334, 157),
        (423, 363, 303),
        (773, 314, 89),
        (582, 317, 218),
        (840, 337, 145),
        (302, 298, 136),
        (895, 304, 177),
    ]:
        threads(x, y, w, 5, "ffcf97", 0.81)
    # High air currents.
    for side in [0, 1]:
        if side:
            add('<g transform="translate(1600 0) scale(-1 1)">')
        lift = 12 * side
        add(
            f'<g transform="translate({side * 45} {lift}) scale({1.16 if side else 1} 1)">'
        )
        path(
            "@high",
            "M-16 10Q18 14 35 9Q55 14 92 17L84 19Q121 23 174 23Q151 26 194 27L290 38Q228 34 170 34L179 37L84 31Q99 36 112 38L-10 29Z",
            0.52,
        )
        path(
            "ffa0a4",
            "M-11 25Q25 30 74 28L60 30 155 34 96 33 130 36 61 32Z M116 25L185 29 110 26Z M164 33L226 34 237 37Z M255 37L311 40H284Z",
            0.41,
        )
        wisp(212, 48, 139, 3, "ff9aaf", 0.33)
        add("</g>")
        if side:
            add("</g>")
    for side in [0, 1]:
        if side:
            add('<g transform="translate(1600 0) scale(-1 1)">')
            spots = [
                (214, 58),
                (287, 92),
                (302, 114),
                (325, 138),
                (383, 156),
                (386, 175),
                (428, 203),
                (458, 223),
                (532, 235),
                (632, 215),
                (667, 223),
                (688, 231),
                (751, 256),
            ]
        else:
            spots = [
                (208, 55),
                (224, 82),
                (236, 98),
                (261, 128),
                (282, 135),
                (301, 166),
                (343, 189),
                (371, 175),
                (438, 215),
                (487, 232),
                (560, 265),
            ]
        for x, y in spots:
            for _ in range(3):
                size = rng.randint(5, 18)
                a = round(rf(0.3, 0.8), 2)
                add(
                    f'<g transform="translate({x + rng.randint(-6, 12)} {y + rng.randint(-7, 5)}) scale({size / 10})">'
                )
                path("ffd798", "M0 1q1-2 3-1q2-4 5-1q3 0 3 2L7 1Q4 3 0 1Z", a)
                add("</g>")
        if side:
            add("</g>")
    return "".join(out)
