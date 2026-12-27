"""Han River, dusk to dawn. A standalone, looping profile landscape."""

import json
import math
from collections import defaultdict
from pathlib import Path
from random import Random

if __package__:
    from .han_rail import train
    from .han_sky import clouds
else:
    from han_rail import train
    from han_sky import clouds

ROOT = Path(__file__).resolve().parents[1]
PERIOD = 24


def gradient(name, colors, direction='x2="0" y2="1"', radial=False):
    tag = "radialGradient" if radial else "linearGradient"
    if radial:
        direction = ""
    stops = "".join(
        f'<stop offset="{pos}" stop-color="#{c}" stop-opacity="{op[0] if op else 1}"/>'
        for pos, c, *op in colors
    )
    return f'<{tag} id="{name}" {direction}>{stops}</{tag}>'


def color(c):
    return f"url(#{c[1:]})" if c.startswith("@") else "#" + c


def rect(x, y, w, h):
    return f"M{x} {y}h{w}v{h}h{-w}Z"


def shape(c, d, a=""):
    return f'<path fill="{color(c)}" d="{d}" {a}/>'


def line(c, d, w=1, a=""):
    return f'<path fill="none" stroke="{color(c)}" stroke-width="{w}" d="{d}" {a}/>'


def disk(x, y, r, c, a=""):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{color(c)}" {a}/>'


def group(paths, attributes=""):
    return f"<g {attributes}>" + "".join(paths) + "</g>"


def blocks(parts, attributes=""):
    return group([shape(c, "".join(p)) for c, p in parts.items()], attributes)


def timing():
    return """<style>
    @keyframes dusk{0%,100%{opacity:0}12%{opacity:.19}26%{opacity:.72}37%,72%{opacity:1}87%{opacity:.44}}
    @keyframes lamps{0%,100%{opacity:.25}15%{opacity:.53}33%,78%{opacity:1}}
    @keyframes dark{0%,16%,95%,100%{opacity:0}39%,72%{opacity:1}}
    @keyframes sunfall{0%,100%{transform:translate(0,0)}38%,65%{transform:translate(97px,225px)}78%{transform:translate(-39px,188px)}}
    @keyframes lunar{from{transform:translate(-70px,55px)}to{transform:translate(120px,-38px)}}
    @keyframes move{from{transform:translateX(-29px)}to{transform:translateX(29px)}}
    @keyframes sunlight{0%,100%{opacity:1}25%,72%{opacity:0}}
    @keyframes west{0%,48%{transform:translateX(3150px)}90%,100%{transform:translateX(-190px)}}
    @keyframes east{0%{transform:translateX(-1350px)}41%,100%{transform:translateX(1820px)}}
    @keyframes glitter{0%,100%{opacity:.21}48%{opacity:1}}
    @keyframes pulse{0%,100%{opacity:.2}25%,72%{opacity:1}}
    @keyframes pan{0%,100%{transform:translate(0,0)}47%{transform:translate(-63px,-6px)}}
    @keyframes near{0%,100%{transform:translate(0px,0px)}49%{transform:translate(-313px,0px)}}
    @keyframes current{0%{opacity:.35;transform:translateX(-6px)}100%{opacity:1;transform:translateX(6px)}}
    @keyframes flight{
      0%,100%{transform:translate(-130px,20px);opacity:1}
      25%{transform:translate(165px,-24px);opacity:1}
      35%{transform:translate(315px,-47px);opacity:0}
      78%{transform:translate(-395px,36px);opacity:0}
      92%{transform:translate(-228px,30px);opacity:1}
    }
    @keyframes flap{0%,100%{transform:scaleY(1)}55%{transform:scaleY(-.45)}}
    @keyframes meteor{0%,76%,100%{opacity:0;transform:translate(160px,-110px)}77%{opacity:.88}83%{opacity:0;transform:translate(-520px,230px)}}
    @keyframes cargo{0%{transform:translateX(-740px)}100%{transform:translateX(0)}}
    @keyframes flare{0%{opacity:0;transform:scale(.1)}2%{opacity:.6;transform:scale(1)}12%,100%{opacity:0;transform:scale(1.6)}}
    @keyframes shell{0%{opacity:0;transform:translateY(300px)}2%{opacity:1}7%{opacity:1;transform:translateY(0)}8%,100%{opacity:0;transform:translateY(0)}}
    @keyframes scatter{
      0%{transform:translate(0,0) scale(.025);opacity:0}
      1%{transform:translate(0,0) scale(.13);opacity:1}
      4%{transform:translate(0,4px) scale(.59);opacity:1}
      7%{transform:translate(0,15px) scale(.85);opacity:.9}
      11%{transform:translate(0,43px) scale(1);opacity:.5}
      16%,100%{transform:translate(0,103px) scale(1.09);opacity:0}
    }
    .dusk{animation:dusk 24s ease-in-out infinite}
    .gold{animation:sunlight 24s ease-in-out infinite}
    .night{animation:dark 24s ease-in-out infinite}
    .lamps{animation:lamps 24s ease-in-out infinite}
    .sun{animation:sunfall 24s ease-in-out infinite}
    .moon{animation:lunar 24s linear infinite}
    .clouds{animation:move 12s ease-in-out infinite alternate}
    .pan{animation:pan 24s ease-in-out infinite}
    .near{animation:near 24s ease-in-out infinite}
    .signal{animation:pulse 2.4s ease-in-out infinite}
    .stars{animation:glitter 3s ease-in-out infinite}
    .tide{animation:current 1.5s ease-in-out alternate infinite}
    .swallows{animation:flight 24s linear infinite}
    .wing{animation:flap 1.6s ease-in-out infinite}
    .west{animation:west 24s linear infinite}
    .east{animation:east 24s linear infinite}
    .traffic{animation:cargo 8s linear infinite}
    .meteor{animation:meteor 12s linear infinite}
    .burst{animation:scatter 24s linear infinite}
    .shell{animation:shell 24s ease-out infinite}
    .flash{animation:flare 24s ease-out infinite}
    @media(prefers-reduced-motion:reduce){*{animation-play-state:paused!important}}
    </style>"""


def paints():
    return "".join(
        [
            gradient(
                "sky",
                [
                    (0, "383990"),
                    (0.33, "ac60ae"),
                    (0.61, "fb8290"),
                    (0.77, "ffb66e"),
                    (1, "fff3c7"),
                ],
            ),
            gradient(
                "blue",
                [(0, "050d32"), (0.36, "172469"), (0.71, "3e54ae"), (1, "b079ba")],
            ),
            gradient("ambr", [(0, "fff7bc"), (1, "fffed5")]),
            gradient("lunarDisc", [(0, "fffdf5"), (1, "c1ebff")]),
            gradient(
                "sea",
                [
                    (0, "ffd09b"),
                    (0.15, "ec8c91"),
                    (0.41, "9d5f96"),
                    (0.69, "423c76"),
                    (1, "21183c"),
                ],
            ),
            gradient(
                "deep",
                [(0, "39488a"), (0.35, "202e66"), (0.94, "080c2a"), (1, "080c2a")],
            ),
            gradient(
                "glow",
                [
                    (0, "fffee0", 1),
                    (0.2, "ffb841", 0.72),
                    (0.5, "ff8128", 0.24),
                    (1, "fc5072", 0),
                ],
                radial=True,
            ),
            gradient(
                "blue-halo",
                [(0, "f2ffff", 0.9), (0.27, "8edfff", 0.34), (1, "1ba2ff", 0)],
                radial=True,
            ),
            gradient(
                "spill",
                [(0, "fffcc7", 0.92), (0.4, "ffe292", 0.48), (1, "ffbf55", 0)],
                radial=True,
            ),
            gradient(
                "lamp",
                [(0, "fffacf", 0.64), (0.32, "ffd975", 0.19), (1, "ffe68d", 0)],
                'x2="1" y2="0"',
            ),
            gradient("mounts", [(0, "583775"), (1, "b85a85")]),
            gradient("shore", [(0, "29265a"), (1, "47316b")]),
            gradient("side", [(0, "3a356b"), (1, "161635")]),
            gradient("main", [(0, "66538d"), (0.43, "383568"), (1, "1b214e")]),
            gradient("edge", [(0, "1c2149"), (1, "0a0d23")]),
            gradient(
                "rails",
                [(0, "d97a74"), (0.11, "734160"), (0.13, "31214a"), (1, "100f28")],
            ),
            gradient(
                "atmo",
                [(0, "ffc873", 0.8), (0.36, "ff8c64", 0.27), (1, "ff6e7d", 0)],
                radial=True,
            ),
            gradient(
                "reflect-fade",
                [(0, "ffffff", 0.37), (0.76, "ffffff", 0.04), (1, "ffffff", 0)],
            ),
            '<mask id="dissolve"><rect x="-200" y="413" width="2000" height="143" fill="url(#reflect-fade)"/></mask>',
            '<clipPath id="waterline"><rect x="-200" y="419" width="2000" height="328"/></clipPath>',
        ]
    )


def sky():
    rng = Random(811)
    r = rng.randint
    out = [
        shape("@sky", rect(0, 0, 1600, 460)),
        shape("@blue", rect(0, 0, 1600, 460), 'class="dusk" opacity="0"'),
    ]
    stars = []
    for k in range(5):
        flicker = []
        for i in range(72):
            x, y = r(0, 1600), r(1, 353)
            if i < 3:
                flicker.append(disk(x, y, 13, "@blue-halo"))
                flicker.append(
                    shape("fff8f7", f"M{x} {y - 6}l1 5 5 1-5 1-1 5-1-5-5-1 5-1Z")
                )
            else:
                flicker.append(
                    disk(
                        x,
                        y,
                        rng.choice([0.6, 0.7, 0.85, 1, 1.6]),
                        rng.choice(["fffaca", "9bebff", "ffffff"]),
                    )
                )
        stars.append(
            group(flicker, f'class="stars" style="animation-delay:-{k * 0.5}s"')
        )
    stars.append(
        group(
            [
                disk(354, 131, 118, "@blue-halo"),
                disk(354, 131, 42, "@lunarDisc"),
                disk(350, 110, 13, "e4f2ff", 'opacity=".55"'),
                disk(375, 129, 10, "cfe8ff", 'opacity=".4"'),
            ],
            'class="moon"',
        )
    )
    for i in range(2):
        stars.append(
            group(
                [
                    shape("deeeff", "M1240 40l-255 126 13-9Z"),
                    disk(985, 166, 8, "@blue-halo"),
                ],
                f'class="meteor" style="animation-delay:-{i * 4.4}s"',
            )
        )
    out.append(group(stars, 'opacity="0" class="night"'))
    out.append(
        group(
            [
                disk(670, 276, 434, "@glow"),
                disk(670, 276, 89, "@ambr"),
                disk(670, 276, 220, "@atmo", 'opacity=".36"'),
            ],
            'class="sun"',
        )
    )
    # Sunset clouds are darkened by the deep blue upper atmosphere at night.
    out.append(
        group(
            [
                '<g id="cloud-paint">' + clouds() + "</g>",
                '<use class="dusk" opacity="0" href="#cloud-paint" style="filter:brightness(.54) hue-rotate(-102deg) saturate(1.12)"/>',
            ],
            'class="clouds"',
        )
    )
    return "".join(out)


def swallows():
    out = []
    for i, (x, y, s) in enumerate(
        [
            (348, 157, 1.3),
            (310, 176, 0.75),
            (368, 189, 0.9),
            (411, 152, 1.04),
            (455, 173, 0.85),
            (480, 157, 0.65),
            (530, 196, 0.48),
            (491, 214, 0.64),
            (462, 222, 0.36),
        ]
    ):
        out.append(
            f'<g transform="translate({x} {y}) scale({s})"><g class="wing" style="animation-delay:-{i % 5 * 0.25:.2f}s">'
            + shape("352444", "M0 2Q-9-7-17-4Q-11-9 0-2Q7-9 14-6Q8-6 0 2Z")
            + "</g></g>"
        )
    return group(out, 'class="swallows"')


def ridge(rng, profile, ink, fray, step=3):
    d = ""
    for (x1, y1), (x2, y2) in zip(profile, profile[1:]):
        for x in range(x1, x2, step):
            y = round(
                y1
                + (y2 - y1) * (x - x1) / (x2 - x1)
                + fray
                * (
                    0.64 * math.sin(x * 0.03)
                    + 0.47 * math.sin(x * 0.092)
                    + rng.uniform(-0.56, 0.56)
                )
            )
            d += f"{x} {y} "
    return shape(ink, "M" + d + "V427H-100Z")


def namsan():
    # The observation deck and red-white antenna stand above the wooded ridge.
    a = []
    a.append(
        shape("4d315f", "M-10 330L-5 167H5L10 330ZM-24 153h48l-6 16-12 5H-6L-18 169Z")
    )
    a.append(shape("f28579", "M-8 304L-5 166H-1L-3 305ZM-29 147h59v3h-58Z"))
    a.append(
        shape(
            "2a2457",
            "M-28 151h56v7h-56ZM-21 133h42v14h-42ZM-12 115h24v18h-24ZM-6 84h12v31H-6Z",
        )
    )
    for y, w in [
        (143, 26),
        (136, 23),
        (127, 15),
        (121, 16),
        (113, 12),
        (103, 9),
        (91, 8),
        (80, 5),
    ]:
        a.extend(
            [
                shape("332655", rect(-w, y, w * 2, 3)),
                shape("ffae80", rect(-w, y, w + 3, 1)),
            ]
        )
    for y in (137, 152, 161):
        w = {137: 20, 152: 26, 161: 17}[y]
        a.append(
            shape("fff6ba", "".join(rect(x, y + 1, 3, 3) for x in range(-w, w, 5)))
        )
    a.extend(
        [shape("d66762", rect(-3, 58, 6, 50)), shape("502657", rect(-1, 34, 2, 45))]
    )
    for y in range(47, 114, 11):
        a.append(shape("ffded4", rect(-2, y, 4, 4)))
    a.append(
        group(
            [
                disk(0, 35, 19, "@glow"),
                disk(0, 35, 3, "ff5a35"),
                disk(0, 35, 1.4, "fff8ce"),
            ],
            'class="signal"',
        )
    )
    a.append(
        group(
            [
                shape(
                    "49e1f3",
                    rect(-25, 151, 50, 3)
                    + rect(-21, 142, 42, 2)
                    + rect(-4, 176, 3, 112),
                ),
                disk(0, 143, 46, "@blue-halo", 'opacity=".5"'),
            ],
            'class="lamps" opacity=".25"',
        )
    )
    return group(a, 'transform="translate(1090 24) scale(.94)"')


def background():
    rng = Random(772)
    r = rng.randint
    out = [
        ridge(
            rng,
            [
                (-110, 232),
                (130, 201),
                (265, 267),
                (377, 242),
                (510, 311),
                (561, 306),
                (621, 335),
                (781, 317),
                (841, 327),
                (872, 298),
                (930, 301),
                (1125, 258),
                (1256, 312),
                (1483, 219),
                (1760, 293),
            ],
            "b76090",
            6,
            6,
        ),
        ridge(
            rng,
            [
                (-110, 285),
                (225, 264),
                (459, 321),
                (680, 361),
                (850, 332),
                (916, 318),
                (1016, 277),
                (1076, 272),
                (1122, 254),
                (1272, 323),
                (1400, 280),
                (1660, 225),
                (1760, 269),
            ],
            "@mounts",
            5,
            4,
        ),
        namsan(),
        ridge(
            rng,
            [
                (-110, 310),
                (118, 260),
                (420, 354),
                (685, 375),
                (854, 339),
                (966, 296),
                (1050, 263),
                (1107, 253),
                (1176, 272),
                (1325, 329),
                (1519, 306),
                (1780, 241),
            ],
            "@shore",
            4,
            2,
        ),
    ]
    out.append(
        group(
            [
                shape("20244e", rect(-110, 323, 1880, 106)),
                shape(
                    "172653",
                    "M-110 263L119 205 264 284 367 284 545 324 683 365 900 330 1090 261 1240 319 1410 270 1620 225 1790 238V422H-110Z",
                ),
            ],
            'class="night" opacity="0" style="mix-blend-mode:soft-light"',
        )
    )
    for i in range(2):
        m = defaultdict(list)
        for x in range(-75, 1710, 11):
            y = 361 + i * 24 + r(-22, 17) - int(49 * abs((x - 686) / 990))
            w = r(11, 27)
            m[
                rng.choice(
                    ["69567e", "7d5678", "645381"]
                    if not i
                    else ["413365", "463b70", "514475"]
                )
            ].append(rect(x, y, w, 424 - y))
            if r(0, 2) == 1:
                m["4a3861"].append(rect(x + 4, y - r(4, 13), 1, 17))
            m["feab86"].append(rect(x, y, 1, 422 - y))
            for j in range(r(3, 9)):
                m[rng.choice(["f7be91", "e39299", "b789ac"])].append(
                    rect(x + r(0, 10), r(y + 3, 409), r(1, 4), 1)
                )
        out.append(blocks(m))
    out.append(
        '<g class="gold"><ellipse cx="670" cy="333" rx="555" ry="185" fill="url(#atmo)" opacity=".62"/></g>'
    )
    return "".join(out)


def city(data):
    rng = Random(29290)
    r = rng.randint
    # (left edge, roof, number of week columns, window pitch)
    lots = [
        (1, 260, 4, 10),
        (62, 209, 6, 12),
        (149, 258, 4, 13),
        (216, 287, 3, 11),
        (265, 233, 4, 13),
        (345, 270, 4, 11),
        (421, 316, 3, 10),
        (505, 325, 3, 9),
        (824, 314, 3, 10),
        (912, 284, 4, 10),
        (1176, 291, 3, 12),
        (1265, 247, 4, 13),
        (1373, 211, 5, 12),
        (1490, 274, 3, 14),
    ]
    assert sum(b[2] for b in lots) == 53
    days = data["days"]
    wk = 0
    out = []
    lights = [[] for i in range(7)]
    lamps = defaultdict(list)
    # Low-rise buildings behind the calendar.
    far = defaultdict(list)
    for x in range(-85, 1750, 19):
        y = r(328, 395) - int(abs(x - 676) * 0.041)
        if 546 < x < 795:
            y = r(363, 386)
        w = r(16, 45)
        far[rng.choice(["312855", "392d61", "423d75", "654773"])].append(
            rect(x, y, w, 421 - y)
        )
        far["da7880"].append(rect(x, y, w, 1))
        if r(0, 7) == 0:
            far["262755"].append(rect(x + 6, y - 20, 1, 20))
            far["ff6088"].append(rect(x + 6, y - 21, 2, 2))
        for yy in range(y + 7, 406, 6):
            far["1f214e"].append(rect(x + 3, yy, w - 4, 2))
            for xx in range(x + 3, x + w - 3, 6):
                if r(0, 4) == 0:
                    lamps[
                        rng.choice(["ffc478", "fba08a", "ff8260", "85c4fa", "a3e4ff"])
                    ].append(rect(xx, yy, r(1, 5), 2))
    out.append(blocks(far))
    out.append(shape("101532", rect(-80, 412, 1880, 12)))
    out.append(blocks(lamps, 'class="lamps" opacity=".25"'))
    for idx, (x, y, n, pitch) in enumerate(lots):
        w = pitch * n + 5
        face = x < 650
        edge = x + w if face else x - 10
        accent = rng.choice(["ffba7b", "d48b9a", "fba79a"])
        # Penthouse, mechanical floor, antenna and sunset rim.
        out.append(
            shape(
                "@side",
                rect(x, y, w, 417 - y)
                + rect(x + 4, y - 7, w - 14, 9)
                + rect(x + 9, y - 11, 10, 7),
            )
        )
        out.append(shape("23204c", rect(edge, y + 2, 11, 413 - y)))
        out.append(
            shape(
                accent,
                rect(edge if face else edge + 8, y, 2, 404 - y) + rect(x, y, w, 2),
            )
        )
        if idx % 3 != 0:
            out.append(
                shape(
                    "2c1e4a", rect(x + 12, y - 29, 1, 19) + rect(x + 17, y - 18, 1, 12)
                )
            )
            out.append(disk(x + 12, y - 29, 2, "ff6757", 'class="signal"'))
        dy = min(15, (398 - y) // 7)
        for k in range(n):
            xx = x + 3 + k * pitch
            out.append(shape("@main", rect(xx, y + 4, pitch - 2, 402 - y)))
            for j in range(7):
                yy = y + 7 + dy * j
                d = rect(xx + 1, yy, pitch - 4, dy - 4)
                out.append(shape("191c42", d))
                offset = (wk + k) * 7 + j
                if offset >= len(days):
                    continue
                count = days[offset]["count"]
                color_id = (
                    0
                    if not count
                    else 1
                    if count < 6
                    else 2
                    if count < 16
                    else 3
                    if count < 35
                    else 4
                    if count < 75
                    else 5
                )
                tone = ["1a1e46", "54578b", "7796cf", "ffc491", "ffdb86", "fffdd4"][
                    color_id
                ]
                cell = f'data-day="{offset}" data-count="{count}"'
                # Each pane corresponds to exactly one recorded day.
                lights[(wk + k) // 8].append(shape(tone, d, cell))
                if count >= 75:
                    lights[(wk + k) // 8].append(
                        disk(xx + pitch // 2, yy + 3, 15, "@glow", 'opacity=".52"')
                    )
                if count > 0:
                    lights[(wk + k) // 8].append(
                        shape(
                            "201e47",
                            rect(xx + (pitch // 2) - 1, yy, 1, dy - 4),
                            'opacity=".45"',
                        )
                    )
        wk += n
        for yy in range(y + 7 + 7 * dy, 409, 7):
            out.append(shape("26244b", rect(x + 1, yy, w - 1, 4)))
            out.append(shape("b386a6", rect(x + 2, yy, r(4, w - 4), 1), 'opacity=".6"'))
        for yy in range(y + 9, 402, 10):
            out.append(shape("413466", rect(edge + 2, yy, 6, 4)))
        if idx in [1, 10, 12]:
            out.append(shape("fd8a8d", rect(x + 3, y + 3, w - 6, 2)))
    out.append(
        shape(
            "080d37",
            rect(-75, 0, 1840, 424),
            'class="night" opacity="0" style="mix-blend-mode:soft-light"',
        )
    )
    for k, parts in enumerate(lights):
        out.append(
            group(
                parts,
                f'class="lamps" opacity=".3" style="animation-delay:-{(6 - k) * 0.47:.2f}s"',
            )
        )
    # Red-painted corner columns and crowns on the twin riverside towers.
    for x, y, w, h in [(62, 209, 77, 23), (149, 258, 57, 16)]:
        bars = (
            rect(x - 2, y - h, 4, 410 - y + h)
            + rect(x + w - 2, y - h, 4, 410 - y + h)
            + rect(x - 2, y - h, w + 4, 5)
        )
        out.append(shape("9b3756", bars))
        out.append(shape("ff755b", bars, 'class="lamps" opacity=".25"'))
        out.append(
            shape(
                "ffbd80",
                rect(x - 1, y - h, w + 3, 1) + rect(x + w - 2, y - h, 1, 400 - y),
            )
        )
        out.append(
            line("be4564", f"M{x + 1} {y - 2}l{w // 2} -{h - 4} {w // 2} {h - 4}", 2)
        )
    for x, y, w in ((1265, 247, 57), (1373, 211, 65)):
        out.append(shape("222657", f"M{x} {y}l{w} -27v27Z"))
        out.append(
            line("7ae7fc", f"M{x} {y}l{w} -27v27", "2", 'class="lamps" opacity=".3"')
        )
        out.append(
            shape(
                "665283",
                rect(x + w - 6, y - 19, 3, 19)
                + rect(x + w - 12, y - 14, 3, 14)
                + rect(x + w - 18, y - 9, 3, 9),
            )
        )
    out.append(shape("10112d", rect(-60, 409, 1860, 14)))
    return "".join(out)


def fireworks():
    """Glowing shells, a bright core and two rings of falling sparks."""
    rng = Random(422)
    out = []
    flashes = []
    for i, (x, y, t, radius, c, tip) in enumerate(
        [
            (738, 159, 9.5, 114, "ffaf61", "fff6b1"),
            (1273, 123, 10.9, 74, "76caff", "b4f3ff"),
            (473, 203, 11.6, 87, "ff6586", "ffdfae"),
            (908, 161, 13.25, 140, "ff727b", "ffffb8"),
            (246, 131, 14.8, 96, "6cf3fc", "ffe6a5"),
            (638, 171, 15.6, 128, "ffe386", "fff7e1"),
            (1174, 183, 16.15, 80, "ff9b6d", "ffd9cd"),
            (1354, 122, 16.63, 90, "f19aff", "ffcdec"),
        ]
    ):
        halo = "@blue-halo" if i in [1, 4] else "@glow"

        def animate(items, cls, offset=0):
            # Negative delays let the first frame and the loop seam agree.
            delay = round(t + offset - PERIOD, 2)
            return group(
                items, f'class="{cls}" opacity="0" style="animation-delay:{delay}s"'
            )

        show = [
            animate(
                [
                    disk(0, 0, 12, halo),
                    disk(0, 0, 2, "fffbe4"),
                    line(tip, "M0 0l3 46", 1.5, 'opacity=".72"'),
                ],
                "shell",
                -1.68,
            ),
            animate([disk(0, 0, 130, halo)], "flash"),
        ]
        for layer in range(2):
            trails = []
            dots = []
            ends = []
            tiny = []
            count = 52 if not layer else 28
            for j in range(count):
                angle = (j + rng.random() * 0.58) * math.tau / count
                dist = rng.uniform(0.75, 1.13) * radius * (0.54 if layer else 1)
                a = math.cos(angle) * dist
                b = math.sin(angle) * dist

                def p(k):
                    return f"{round(a * k)} {round(b * k - 15 * k * (1 - k))}"

                trails.append(
                    f"M{p(0.35)}Q{round(a * 0.82)} {round(b * 0.81 - 8)} {p(1)}"
                )
                ends.append(f"M{p(0.76)}L{p(1)}")
                dots.append(f"M{p(1)}h.1")
                tiny.append(f"M{p(rng.uniform(0.46, 0.8))}h.1")
            sparks = [
                line(c, "".join(trails), 2.1, 'opacity=".41"'),
                line(c, "".join(ends), 2.2),
                line(tip, "".join(dots), 3.7, 'stroke-linecap="round"'),
                line(tip, "".join(tiny), 1.9, 'stroke-linecap="round"'),
            ]
            show.append(animate(sparks, "burst", 0.1 * layer))
        out.append(group(show, f'transform="translate({x} {y})"'))
        # A broken column of light tracks this burst on the water below.
        ripple = Random(31 + i)
        glints = "".join(
            rect(
                ripple.randint(-44, 18),
                ripple.randint(-47, 58),
                ripple.randint(5, 53),
                ripple.choice([1, 2, 3]),
            )
            for _ in range(44)
        )
        reflection = animate(
            [disk(0, 0, 92, halo, 'opacity=".42"'), shape(c, glints, 'opacity=".86"')],
            "flash",
        )
        flashes.append(
            group([reflection], f'transform="translate({x + 42} 502) scale(.84 .9)"')
        )
    return "".join(out), "".join(flashes)


def water(flash):
    rng = Random(122)
    r = rng.randint
    surface = [
        shape("@sea", rect(-120, 416, 1950, 323)),
        shape("@deep", rect(-120, 416, 1950, 323), 'class="dusk" opacity="0"'),
        '<g mask="url(#dissolve)"><use href="#town" transform="translate(0 840) scale(1 -1)"/></g>',
        group(
            [
                '<ellipse cx="670" cy="454" rx="387" ry="168" fill="url(#atmo)"/>',
                '<ellipse cx="676" cy="417" rx="117" ry="217" fill="url(#spill)"/>',
            ],
            'class="gold"',
        ),
        flash,
    ]
    # Long, broken shafts of light skim the water.
    for idx in range(6):
        fields = defaultdict(list)
        day = defaultdict(list)
        night = defaultdict(list)
        for i in range(175):
            x, y = r(-48, 1775), r(423, 612)
            w = r(6, 95)
            fields[
                rng.choice(["ffddbc", "2c255d", "fcbdce", "404073", "ff95a2"])
            ].append(rect(x, y, w, r(1, 2)))
        for i in range(39):
            y = r(423, 606)
            x = round(rng.gauss(670, 24 + 0.31 * (y - 417)))
            day[rng.choice(["fff2bc", "ffce87", "ffcb76", "ffe4a9"])].append(
                rect(x, y, r(3, 38), r(1, 3))
            )
        for x in [
            91,
            207,
            280,
            407,
            513,
            565,
            765,
            876,
            945,
            1083,
            1184,
            1279,
            1408,
            1536,
            1652,
        ]:
            tone = rng.choice(["ffc577", "ff9a71", "ff6780", "91c7ff", "53eaff"])
            for i in range(6):
                y = round(424 + rng.random() ** 1.6 * 139)
                night[tone].append(
                    rect(
                        round(rng.gauss(x, 4 + 0.117 * (y - 417))), y, r(4, 28), r(1, 3)
                    )
                )
        surface.append(
            group(
                [
                    blocks(fields, 'opacity=".32"'),
                    blocks(day, 'class="gold"'),
                    blocks(night, 'class="lamps" opacity=".25"'),
                ],
                f'class="tide" style="animation-delay:-{idx * 0.4:.1f}s"',
            )
        )
    return group(surface, 'clip-path="url(#waterline)"')


def far_road():
    rng = Random(331)
    r = rng.randint
    out = [
        shape("28224b", rect(-100, 421, 1900, 6)),
        shape("ff9862", rect(-100, 420, 1900, 2)),
    ]
    for x in range(-70, 1760, 97):
        out.append(shape("362753", f"M{x} 426h20l-6 6v13h-8v-13Z"))
        out.append(shape("ffad69", rect(x + 6, 434, 2, 9)))
        out.append(line("2c204f", f"M{x} 421v-15l5-3M{x + 48} 421v-15l5-3", 1.3))
        for xx in (x, x + 48):
            out.append(disk(xx + 6, 402, 12, "@glow"))
            out.append(disk(xx + 6, 402, 2, "fffce0"))
    cars = []
    for i in range(47):
        x = r(0, 735)
        cars.append(
            shape(
                rng.choice(["ffd495", "fff6ca", "ff5666", "ff5b44"]),
                rect(x, 418, r(2, 8), 2),
            )
        )
    out.append(
        group(
            ['<g id="traffic-lights">' + "".join(cars) + "</g>"]
            + [
                f'<use href="#traffic-lights" x="{x}"/>'
                for x in (-740, 740, 1480, 2220)
            ],
            'class="traffic"',
        )
    )
    return "".join(out)


def crossing():
    # Layered braces and cedar-coloured steel form the near railway bridge.
    out = []
    dark = "110f29"
    out.append(shape(dark, rect(-200, 639, 2350, 21) + rect(-200, 692, 2350, 18)))
    out.append(shape("@rails", rect(-200, 642, 2350, 13)))
    for x in range(-200, 2030, 116):
        out.append(shape("100d24", f"M{x} 657h23l35 35 36-35h24l-48 46H{x + 45}Z"))
        out.append(line("65304e", f"M{x + 16} 657l42 40 43-40", 3))
        out.append(line("241942", f"M{x} 689l46-32h17l47 35", 7))
        out.append(shape("211632", rect(x, 649, 12, 63)))
        out.append(shape("c57169", rect(x, 649, 12, 2)))
        for y in (653, 689, 698):
            out.append(disk(x + 6, y, 1.8, "915473"))
        out.append(shape(dark, rect(x, 631, 4, 9)))
    out.append(shape("20152e", rect(-200, 629, 2370, 3)))
    out.append(shape("130e28", rect(-200, 704, 2370, 21)))
    out.append(line("915366", "M-180 699H2130", 1))
    for x in (36, 558, 1080, 1602, 2124):
        out.append(shape("0e0e22", f"M{x} 651h94l-22 44v33H{x + 20}v-33Z"))
    return "".join(out)


def catenary():
    out = []
    ink = "181532"
    out.append(line(ink, "M-303 552H2271", 2))
    for x in range(-371, 2180, 584):
        # Catenary hangers have variable length above the contact line.
        out.append(line(ink, f"M{x} 479q292 134 584 0", 2))
        out.append(line(ink, f"M{x} 460q292 110 584 0", 1.25))
        out.append(line(ink, f"M{x} 466q292 112 584 0", 1))
        for k in range(1, 8):
            p = k / 8
            out.append(
                line(ink, f"M{x + 73 * k} {round(479 + 268 * p * (1 - p))}V552", 1)
            )
        out.append(
            shape(
                ink,
                rect(x - 4, 436, 9, 215)
                + rect(x - 10, 611, 22, 43)
                + rect(x - 10, 477, 53, 4)
                + rect(x - 10, 455, 35, 4),
            )
        )
        out.append(
            line(
                ink,
                f"M{x} 502l33-23M{x - 14} 457l14 14M{x} 456l28 22M{x + 12} 459v-12",
                3,
            )
        )
        for y in [447, 450, 453]:
            out.append(shape(ink, rect(x + 8, y, 9, 2)))
        out.append(shape("c97873", rect(x + 4, 495, 1, 111)))
        out.append(shape(ink, rect(x - 9, 526, 18, 26)))
        out.append(shape("ec9954", rect(x - 7, 530, 4, 15)))
        out.append(shape("fbce94", rect(x - 7, 545, 4, 3)))
    return "".join(out)


def railway():
    out = []
    # Run the trains in opposite directions on separate tracks, once each cycle.
    out.append(f'<defs><g id="train">{train()}</g></defs>')
    for flip in [True, False]:
        move = "west" if flip else "east"
        # Travel is linear and off-screen at the moment the animation resets.
        css = f'class="{move}" style="animation-delay:-{0 if flip else 2.8}s"'
        start = "translate(3180 0)" if flip else "translate(-456 0)"
        out.append(
            f'<g transform="translate(0 554)"><g {css} transform="{start}"><g transform="scale({-1 if flip else 1} 1)">'
        )
        out.append(shape("@lamp", "M1180 47L1483 16V87L1180 59Z", 'opacity=".74"'))
        out.append('<use href="#train"/>')
        out.append(disk(1191, 54, 45, "@glow", 'opacity=".6"'))
        out.append("</g></g></g>")
    return "".join(out)


def foreground():
    rng = Random(721)
    r = rng.randint
    out = []
    for origin, direction in ((-10, 1), (1670, -1)):
        leaves = []
        for k in range(104):
            x = r(-10, 241)
            y = round(601 + 0.39 * x + r(-23, 43))
            lean = r(-57, 49)
            leaves.append(
                f"M{x} 727Q{x - lean // 2} {y + 50} {x + lean} {y}Q{x + 3} {y + 65} {x + 7} 727Z"
            )
        out.append(
            shape(
                "0a0d21",
                "".join(leaves),
                f'transform="translate({origin} 0) scale({direction} 1)"',
            )
        )
    return "".join(out)


def render(data, *, animated=True):
    values = data["days"]
    if not 365 <= len(values) <= 371 or any(
        type(row["count"]) is not int or row["count"] < 0 for row in values
    ):
        raise ValueError("Expected 365–371 daily contribution counts")
    burst, flash = fireworks() if animated else ("", "")
    parts = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="1600" height="720" viewBox="0 0 1600 720" role="img" aria-label="김준희의 GitHub 기여 기록으로 불이 켜지는 한강의 저녁 열차">',
        timing() if animated else "",
        "<defs>",
        paints(),
        "</defs>",
        sky(),
        swallows(),
        burst,
        '<g class="pan">',
        '<g id="town">',
        background(),
        city(data),
        "</g>",
        water(flash),
        far_road(),
        "</g>",
        railway(),
        '<g class="near">',
        crossing(),
        catenary(),
        "</g>",
        foreground(),
        "</svg>",
    ]
    return "".join(parts) + "\n"


if __name__ == "__main__":
    data = json.loads((ROOT / "data/contributions.json").read_text(encoding="utf-8"))
    for animated, suffix in ((True, ""), (False, "-still")):
        (ROOT / "assets" / f"han-river{suffix}.svg").write_text(
            render(data, animated=animated), encoding="utf-8"
        )
