"""Generate the animated Sky Forest from the public GitHub calendar."""

import json
import math
import random
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def render(data: dict, *, animated: bool = True) -> str:
    """Draw a 53-week landscape, retaining the chronological order of the days."""
    days = [row["count"] for row in data["days"]]
    if not 365 <= len(days) <= 371 or any(type(n) is not int or n < 0 for n in days):
        raise ValueError("Expected 365 to 371 daily contribution counts")
    rng = random.Random(2887)
    r = rng.randint
    pick = rng.choice
    out = []
    add = out.append

    def path(d, c, extra=""):
        add(f'<path fill="#{c}" d="{d}"{extra}/>')

    def use(name, x, y, s=1, metadata=""):
        sc = f" scale({s})" if s != 1 else ""
        add(f'<use href="#ff-{name}" transform="translate({x} {y}){sc}"{metadata}/>')

    def dot(x, y, r, c):
        add(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#{c}"/>')

    def line(d, c, w=1):
        add(f'<path fill="none" stroke="#{c}" stroke-width="{w}" d="{d}"/>')

    def start(name):
        add('<g id="ff-' + str(name) + '">')

    def end():
        add("</g>")

    grounds = ["a9d965", "b5de70", "bcd865", "b1d658", "91ce66"]
    rivers = ["5ad8cf", "53d3d5", "4fd4c7"]

    def scenery():
        add("""<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="480" viewBox="0 0 1200 480" role="img" aria-label="김준희의 1년 기여 기록으로 자란 하늘 숲">
        <defs>
        <style>""")
        if animated:
            add("""
        @keyframes ff-spin{to{transform:rotate(360deg)}}
        @keyframes ff-splash{to{stroke-dashoffset:-40}}
        @keyframes ff-drift{to{transform:translateX(38px)}}
        @keyframes ff-mist{to{transform:translate(25px,-5px)}}
        @keyframes ff-flight{to{transform:translate(32px,-8px)}}
        @keyframes ff-beat{0%,100%{transform:scaleY(1)}55%{transform:scaleY(-.35)}}
        @keyframes ff-rise{
          0%{transform:translate(0px,0px) scale(.48);opacity:0}
          17%{opacity:.8}
          65%{transform:translate(9px,-15px) scale(1);opacity:.48}
          100%{transform:translate(17px,-28px) scale(1.25);opacity:0}
        }
        .ff-blade{animation:ff-spin 9s linear infinite;transform-origin:0 0}
        .ff-wisp{animation:ff-rise 4.5s linear infinite}
        .ff-cloud{animation:ff-drift 13s ease-in-out alternate infinite}
        .ff-mist{animation:ff-mist 8s ease-in-out alternate infinite}
        .ff-birds{animation:ff-flight 11s ease-in-out alternate infinite}
        .ff-wing{animation:ff-beat 2.7s ease-in-out infinite}
        .ff-water{animation:ff-splash 1.25s linear infinite}
        @media(prefers-reduced-motion:reduce){
          .ff-blade,.ff-wisp,.ff-cloud,.ff-mist,.ff-birds,.ff-wing,.ff-water{animation:none}
          .ff-wisp{opacity:0}
        }
        """)
        else:
            add(".ff-wisp{opacity:0}")
        add("""</style>
        <linearGradient id="ff-sky" x2="0" y2="1"><stop stop-color="#92dada"/><stop offset=".56" stop-color="#fffad6"/><stop offset="1" stop-color="#c2ebdf"/></linearGradient>
        <linearGradient id="ff-fog" x2="0" y2="1" spreadMethod="pad"><stop stop-color="#e7faf1" stop-opacity="0"/><stop offset="1" stop-color="#e7faf1"/></linearGradient>
        <linearGradient id="ff-fall" x2="0" y2="1"><stop stop-color="#7bf4e7"/><stop offset=".59" stop-color="#5ccbd1"/><stop offset="1" stop-color="#dcfafa" stop-opacity="0"/></linearGradient>""")
        # A narrow sun-facing side, a broad shaded side, and three tiers of boughs
        for i, (a, b, c) in enumerate(
            [
                ("72bd67", "26786a", "17545a"),
                ("439963", "12655b", "113e4a"),
                ("55b393", "20867b", "155659"),
                ("a2cc59", "499856", "236452"),
                ("fabc47", "dc722f", "a23d36"),
                ("29926c", "176859", "0f3b43"),
            ]
        ):
            start("t" + str(i))
            path("M-2 1v-19h4V0l-2 2Z", "613f34")
            path("M1-2l7 0 3 1-7 2-3-1Z", "205341", ' opacity=".32"')
            for w, h, y in [(15, 35, 7), (12, 30, 20), (9, 27, 32)]:
                path(f"M0-{y + h}L{w}-{y + 2} 0-{y - 3} -{w}-{y + 2}Z", c)
                path(f"M0-{y + h}L-{w}-{y + 2} -3-{y - 1}Z", a)
                path(f"M0-{y + h}L-{w // 2}-{y + 7} -1-{y - 2} {w // 2}-{y}Z", b)
            end()
        start("b")
        path("M-9 0l2-6 7-4 8 4 2 7-9 4Z", "639447")
        path("M-9 0l2-6 7-4 4 6-3 5Z", "a4cd5a")
        path("M-9 0l7-4 3 5 0 4Z", "7fbd53")
        end()
        start("flower")
        path("M-5 2l-3-6 7 4 3-8 1 7 4-2-2 5Z", "499550")
        for x, y, c in [(-5, -5, "fff8cb"), (2, -7, "ff8545"), (6, -2, "fffce7")]:
            dot(x, y, 2, c)
        end()
        start("hut")
        path("M-24 1l34-9 40 3-25 11-31 1Z", "345638", ' opacity=".36"')
        path("M-24 0v-23l14-18L4-20V7Z", "fff0ba")
        path("M4 7v-27l23-10v28Z", "d69b63")
        path("M-30-19l19-29L8-17l-5 1-14-23-14 22Z", "8b3a29")
        path("M-11-48l25-9 19 30L8-17Z", "db462c")
        path("M-11-48l25-9 2 3-25 9Z", "ffbe6c")
        path("M-30-19l19-29 2 3-17 28Z", "ff824a")
        path(
            "M-15 2v-17l8 2V5ZM-22-10v-7l4 1v7ZM-3-6v-7l4 1v7ZM-14-23l5 1v-6l-5-1ZM10-4v-10l6-2v10ZM20-9v-9l5-2v9Z",
            "4f4039",
        )
        path("M11-7v-6l4-1v6ZM21-11v-6l3-1v6Z", "ffc84d")
        path("M10-43v-14l5 1v14Z", "cc703d")
        path("M15-42v-14l3-1v12Z", "78342e")
        end()
        start("tower")
        path("M-32 1l36-12 48 6L15 9Z", "205141", ' opacity=".4"')
        path("M-27-43l21-25 23 23v44L-7 9l-20-10Z", "f3e3b0")
        path("M-10-59L18-69 40-44 11-33Z", "b53b2b")
        path("M12-34l26-10v35L12 3Z", "bd8c62")
        path("M-22-61L1-54v65L-22 1Z", "fff4ce")
        path("M1-54l19-7V2L1 11Z", "ceab77")
        path("M-28-63l22-10 31 10L1-50Z", "674330")
        path("M-28-63l24-55L1-53Z", "3e8287")
        path("M1-53l-5-65 29 55Z", "264e64")
        path("M-4-115v-14l13 4-11 4Z", "ef6c34")
        path(
            "M-17-25v-17q4-11 8 2v17ZM-6-22v-17q3-9 5 1v17ZM6-22v-18q4-11 8-2v17ZM-15 4V-7q3-10 8-2V7ZM23-15v-15l4-1v15ZM30-18v-15l4-1v15Z",
            "6e4434",
        )
        path("M-15-28v-12l2 1v12ZM8-26v-13l2-1v13Z", "ffc04c")
        end()
        start("mill")
        path("M-14 1l45-7 11 4-35 8Z", "244938", ' opacity=".32"')
        path("M-14 0l6-61H8l6 61-12 6Z", "fffde8")
        path("M-1 5l4-66h5l6 61-12 6Z", "b8cfc0")
        path("M-15-59l14-21 16 21-12 6Z", "e85632")
        path("M-15-59l14-21 4 27Z", "ff9958")
        path("M-8 2v-14l6 1V4ZM-6-25v-6l5 1v6Z", "714838")
        end()
        start("rotor")
        for rot in [0, 90, 180, 270]:
            add(f'<g transform="rotate({rot})">')
            path("M-1 0V-53h11v34H2V0Z", "8c4f39")
            path("M1-52h8v32H1Z", "fffde9")
            line("M1-44h8M1-36h8M1-28h8", "a8693a")
            end()
        dot(0, 0, 5, "703724")
        dot(-1, -1, 3, "ffb74e")
        end()
        start("cloud")
        path("M-78 0h21l9-9 16 2 19-20 22 2 19 15 21-2L64 0h20L56 4H-65Z", "ffffef")
        path("M-52 3H49l-16 4h-70Z", "eaf8e6")
        end()
        start("bird")
        path("M-9-3L-4-3 0 0 4-4 9-5 4-2 0 3 -4-1Z", "2a5760")
        end()
        for top in grounds + rivers:
            start("tile-" + top)
            left, right = (
                ("3cbaba", "248ea8") if top in rivers else ("94ad46", "48734b")
            )
            path("M-20 0H20v22L0 33l-20-11Z", right)
            path("M-20 0L0 9v24l-20-11Z", left)
            path("M-20 0L0-11 20 0 0 11Z", top)
            end()
        add('</defs><rect width="1200" height="480" fill="url(#ff-sky)"/>')
        dot(822, 114, 77, "ffedaa")
        dot(822, 114, 69, "fff9cf")
        add('<g opacity=".85" class="ff-cloud">')
        for x, y, s in [
            (72, 98, 0.8),
            (270, 75, 0.55),
            (680, 117, 0.78),
            (883, 113, 1),
            (1110, 75, 0.6),
            (1004, 82, 0.34),
            (520, 55, 0.42),
        ]:
            use("cloud", x, y, s)
        end()
        for i, (x, y, w) in enumerate(
            [
                (-44, 97, 295),
                (132, 107, 302),
                (277, 42, 342),
                (432, 127, 220),
                (658, 71, 335),
                (1000, 122, 311),
                (1124, 85, 246),
            ]
        ):
            add(f'<g transform="translate({x} {y}) scale({round(w / 300, 2)})">')
            path(
                "M-300 230L-108 91 -78 78 -53 42 -34 34 0 0 44 26 82 82 114 94 285 230Z",
                "b9dfd0",
            )
            path("M0 0l44 26 38 56 32 12 171 136H-64L-22 75 5 44-6 22Z", "96cfc5")
            path(
                "M-78 78l25-36 19-8L0 0l44 26 38 56-34-30-9 3-23-25-4 12-15-8-23 22 3-14Z",
                "fffbe0",
            )
            path("M0 0l44 26 38 56-34-30-9 3-23-25-4 12-9-17Z", "d5ece0")
            end()
        add(
            '<rect y="261" width="1200" height="220" fill="#e7faf1"/><rect y="12" width="1200" height="250" fill="url(#ff-fog)"/>'
        )
        add('<g class="ff-birds">')
        for x, y, s in [
            (401, 80, 0.8),
            (428, 70, 1.1),
            (453, 80, 0.55),
            (789, 89, 0.62),
            (807, 80, 0.74),
            (834, 74, 1.15),
            (854, 80, 0.5),
        ]:
            add(f'<g transform="translate({x} {y}) scale({s})">')
            add(f'<g class="ff-wing" style="animation-delay:-{x % 23 / 10}s">')
            use("bird", 0, 0)
            end()
            end()
        end()
        for x, y, s in [
            (147, 387, 1.8),
            (595, 430, 2.1),
            (962, 378, 1.6),
            (1183, 323, 1.9),
            (0, 322, 1.5),
            (350, 330, 0.9),
            (766, 300, 0.75),
        ]:
            use("cloud", x, y, s)

    scenery()
    # Three floating islands. Calendar columns run left to right, days run back to front.
    groups = [(0, 14), (15, 34), (35, 52)]
    streams = [4, 5, 25, 26, 43, 44]
    homes = {
        (9, 3): ("mill", 1.13),
        (29, 3): ("tower", 1.1),
        (38, 3): ("hut", 1.08),
        (40, 4): ("hut", 0.84),
        (6, 5): ("hut", 0.88),
        (13, 4): ("hut", 0.61),
        (18, 3): ("hut", 1.15),
        (22, 5): ("hut", 0.74),
        (32, 4): ("hut", 0.78),
        (47, 3): ("mill", 1.12),
        (49, 5): ("hut", 0.79),
    }
    cells = []
    for g, (a, b) in enumerate(groups):
        for i in range(a, b + 1):
            t = (i - a) / (b - a)
            for j in range(7):
                k = i * 7 + j
                count = days[k] if k < len(days) else 0
                x = 54 + 19 * i + 52 * g
                row = j * 2 + i % 2
                y = 182 + row * 10
                peak = round(25 * math.sin(t * math.pi)) + round(
                    24 * math.cos((i - [9, 21, 47][g]) * 0.54) * (1 - 0.13 * j)
                )
                h = peak + min(30, int(math.sqrt(count) * 1.35)) + r(0, 4)
                if i in streams:
                    h = (
                        round(
                            25
                            * math.sin(
                                (i - streams.index(i) % 2 + 0.5 - a) * math.pi / (b - a)
                            )
                        )
                        + round(
                            24
                            * math.cos(
                                (i - streams.index(i) % 2 + 0.5 - [9, 21, 47][g]) * 0.54
                            )
                            * (1 - 0.13 * j)
                        )
                        - 3
                    )
                cells.append((row, i, j, x, y - h, count, peak))
    # Cliffs at the exposed edges and beneath water
    for row, i, j, x, y, n, p in sorted(cells):
        if j < 6 and i not in (0, 14, 15, 34, 35, 52):
            continue
        dh = (
            round(32 + min(24, math.sqrt(n)) + max(0, p) * 1.55 + r(8, 41))
            if j == 6
            else 43
        )
        add(f'<g transform="translate({x} {y})">')
        path(
            f"M-19 0h38v{dh - 9}L1 {dh} -19 {dh - 4}Z",
            pick(["384a51", "30464c", "3f5054"]),
        )
        path(f"M-19 0L0 8v{dh - 1}l-19-9Z", pick(["6d7060", "5c655e", "7b7661"]))
        path(f"M-19 0h38v{dh // 3}L0 {dh // 3 + 13}l-19-14Z", "655243")
        path(f"M-19 0L0 7v{dh // 3 + 5}l-19-12Z", "987454")
        path(f"M-18 27L-7 32v{dh // 4}l-11 3Z", "897660")
        path("M0 24l11-7 8 3v12L1 41Z", "52524b")
        path(f"M-19 {dh - 20}l19 8 19-10v12L1 {dh}l-20-8Z", "30424a")
        if j == 6:
            path(f"M-14 {dh // 3}l9 6V{dh + 5}l-9-6Z", "736853")
            path(f"M-5 {dh // 3 + 6}l7-4V{dh}l-7 5Z", "3a4444")
            if i % 3:
                path("M-13 21v16l5 2v-7l4 2v-9Z", "64934a")
                path("M6 22v22l3-2v-9l6-6v-8Z", "38684b")
        end()
    for row, i, j, x, y, n, p in sorted(cells):
        water = i in streams
        k = i * 7 + j
        # Fill unused slots in a partial week without fabricating contributions.
        meta = f' data-day="{k}" data-count="{n}"' if k < len(days) else ""
        use("tile-" + pick(rivers if water else grounds), x, y, metadata=meta)
        if water:
            # Stream tiles use increasing glint intensity to keep their surface connected.
            shimmer = round(min(0.99, 0.16 + math.sqrt(n) / 12), 2)
            path(
                f"M{x - 14} {y}l12-6 3 1-12 6ZM{x} {y + 6}l11-6 2 1-11 6Z",
                "e6fff8",
                f' opacity="{shimmer}"',
            )
    # A ribbon of falling water follows each river over the edge of its island.
    for row, i, j, x, y, n, p in cells:
        if j != 6 or i not in streams[::2]:
            continue
        edge = 20 if i % 2 == 0 else 0
        add(
            f'<g transform="translate({x} {y})"><path fill="url(#ff-fall)" d="M-19 0L0 10 19 {edge} 38 {edge - 10}v151h-57Z"/>'
        )
        for xx in range(-18, 38, 3):
            top = round(
                (xx + 19) * 10 / 19
                if xx < 0
                else 10 + xx * (edge - 10) / 19
                if xx < 19
                else edge - (xx - 19) * 10 / 19
            )
            v = 35 + (xx * 3) % 88
            if xx % 2:
                add(
                    f'<path class="ff-water" style="animation-delay:-{(xx + i) % 11 / 10}s" d="M{xx} {top}v{v}" stroke="#e6fffa" stroke-width="2" stroke-dasharray="{xx % 13 + 12} {28 - xx % 13}" opacity=".82"/>'
                )
            else:
                add(
                    f'<path d="M{xx} {top}v{v // 2}" stroke="#14869e" stroke-width="3" opacity=".25"/>'
                )
            dot(xx, top - 3, (2 + xx % 2), "a9fff1")
        end()
    # Two timber footbridges in the valleys
    for i in (14, 34):
        x, y = next((xx, yy) for _, ii, j, xx, yy, _, __ in cells if ii == i and j == 4)
        x2, y2 = next(
            (xx, yy) for _, ii, j, xx, yy, _, __ in cells if ii == i + 1 and j == 4
        )
        add(
            f'<g transform="translate({x} {y}) skewY({round(math.degrees(math.atan2(y2 - y, 71)), 2)})">'
        )
        for indent in (-3, 5):
            line(f"M10 {indent} Q35 {indent + 15} 62 {indent}", "684630", 2)
            line(f"M10 {indent - 12} Q35 {indent + 3} 62 {indent - 12}", "6c4c36", 1.5)
            for t in range(11):
                z = round(4 * t * (10 - t) * 0.07)
                xx = 10 + 5 * t
                if not t % 3:
                    line(f"M{xx} {indent + z}v-14", "76543f", 2)
                if indent == -3:
                    path(f"M{xx} {z - 3}h4l2 9h-4Z", ("c57f43", "f1bf72")[t % 2])
        end()
    # Plants rendered from back to front, scaling by daily activity
    for row, i, j, x, y, n, p in sorted(cells):
        if i in streams:
            continue
        near = min((math.hypot(i - a, j - b) for a, b in homes if j >= b), default=9)
        if (i, j) in homes:
            obj, s = homes[i, j]
            # Keep animated groups in the displayed tree, outside SVG use instances.
            add(f'<g transform="translate({x} {y}) scale({s})">')
            use(obj, 0, 0)
            if obj == "mill":
                speed = 9 if i == 9 else 11
                add('<g transform="translate(-2 -58) rotate(33)">')
                add(f'<g class="ff-blade" style="animation-duration:{speed}s">')
                use("rotor", 0, 0)
                end()
                end()
            elif obj == "hut":
                add('<g transform="translate(14 -58)">')
                for puff in range(3):
                    delay = round((1.5 * puff + i / 3) % 4.5, 2)
                    add(f'<g class="ff-wisp" style="animation-delay:-{delay}s">')
                    dot(0, 0, 4.5, "fffbe4")
                    end()
                end()
            end()
            continue
        if (
            (i in [14, 15, 34, 35] and j >= 4)
            or not n
            or near < 1.95
            or (j == 6 and n < 20)
        ):
            if n:
                use(pick(["flower", "b"]), x, y, 0.8)
            continue
        s = round((0.39 + 0.104 * math.sqrt(n)) * (0.65 if j == 6 else 1), 2)
        if j <= 1:
            s = round(s * 1.15, 2)
        s = min(s, round((y - 16) / 59, 2))
        if i in (9, 29, 47) and j > 3:
            s = min(s, 0.47)
        use("t" + str(pick([0, 0, 1, 1, 2, 3, 5, 5, 5, 4])), x + r(-3, 3), y, s)
    add('<g class="ff-mist">')
    for x, y, s in [
        (70, 423, 0.64),
        (513, 401, 0.74),
        (1050, 452, 0.95),
        (805, 385, 0.56),
        (362, 379, 0.44),
    ]:
        use("cloud", x, y, s)
    end()
    add("</svg>")
    return "".join(out) + "\n"


if __name__ == "__main__":
    snapshot = json.loads(
        (ROOT / "data/contributions.json").read_text(encoding="utf-8")
    )
    (ROOT / "assets/sky-forest.svg").write_text(render(snapshot), encoding="utf-8")
    (ROOT / "assets/sky-forest-still.svg").write_text(
        render(snapshot, animated=False), encoding="utf-8"
    )
