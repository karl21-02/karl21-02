"""Draw the public contribution calendar above Earth's night side, without JS."""

from datetime import date, timedelta
from html import escape
import json
from pathlib import Path
from random import Random

ROOT = Path(__file__).resolve().parents[1]
MONTHS = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()
# The visible legend gives absolute thresholds. Weekly lights use the same data.
BINS = (0, 1, 10, 30, 60, 100)
COLORS = ("#13243f", "#1b447a", "#206abe", "#149eff", "#39d6ff", "#c1faff")
W, H = 1200, 538

STYLE = """
<style>
text {font-family:'Helvetica Neue', Arial, sans-serif; fill:#ecf8ff}
.mono {font-family:'SFMono-Regular',Consolas,Menlo,monospace;fill:#acc9e4;font-size:15px}
.dim {fill:#a7c7e6;font-size:17px}
.number {font-size:33px;font-weight:600;letter-spacing:-1px}
@media(max-width:600px){
.mono {font-size:20px}
.dim {font-size:21px}
.number {font-size:39px}
}
@keyframes drift {from{transform:translate(-9px,2px)}to{transform:translate(11px,-4px)}}
@keyframes flicker {0%,100%{opacity:.35}55%{opacity:1}}
@keyframes pass {0%,8%{transform:translateX(-110px)}82%,100%{transform:translateX(1380px)}}
@keyframes orbit {0%{opacity:0;transform:translate(450px,-33px)}10%,74%{opacity:1}95%,100%{opacity:0;transform:translate(1230px,-90px)}}
@keyframes wave {0%,100%{opacity:.63}50%{opacity:1}}
@media (prefers-reduced-motion:no-preference) {
.satellite {animation:drift 9s ease-in-out infinite alternate}
.star {animation:flicker 5s ease-in-out infinite}
.scan {animation:pass 13s cubic-bezier(.4,.08,.55,.97) infinite}
.trail {animation:orbit 22s linear infinite}
.beacon {animation:wave 2.7s ease-in-out infinite}
}
</style>"""

DEFS = """
<defs>
<linearGradient id="atmosphere" x2="0" y2="1">
<stop stop-color="#01040e"/><stop offset=".29" stop-color="#071833"/>
<stop offset=".46" stop-color="#06132a"/><stop offset="1" stop-color="#020712"/>
</linearGradient>
<radialGradient id="sun">
<stop stop-color="#fff"/><stop offset=".075" stop-color="#dcffff"/>
<stop offset=".2" stop-color="#6dd8ff" stop-opacity=".93"/>
<stop offset=".55" stop-color="#0b78ff" stop-opacity=".4"/>
<stop offset="1" stop-color="#123fff" stop-opacity="0"/>
</radialGradient>
<radialGradient id="haze"><stop stop-color="#6edfff"/><stop offset=".35" stop-color="#1589ff" stop-opacity=".64"/>
<stop offset="1" stop-color="#2338eb" stop-opacity="0"/></radialGradient>
<linearGradient id="glare"><stop stop-color="#2062ed" stop-opacity="0"/>
<stop offset=".24" stop-color="#258aff"/><stop offset=".53" stop-color="#c8fcff"/><stop offset=".76" stop-color="#41a3ff"/><stop offset="1" stop-color="#339aff" stop-opacity="0"/></linearGradient>
<linearGradient id="planet" x1=".36" y1=".03" x2=".5" y2=".95">
<stop stop-color="#3677ad"/><stop offset=".2" stop-color="#1b4f8b"/><stop offset=".48" stop-color="#0c2348"/><stop offset="1" stop-color="#010817"/></linearGradient>
<linearGradient id="night" x2="0" y2="1">
<stop stop-color="#020916" stop-opacity="0"/><stop offset=".77" stop-color="#020a1b" stop-opacity=".85"/><stop offset="1" stop-color="#020817"/>
</linearGradient>
<linearGradient id="sweep">
<stop stop-color="#89e9ff" stop-opacity="0"/><stop offset=".91" stop-color="#d4fcff" stop-opacity=".36"/><stop offset="1" stop-color="#69dbff" stop-opacity="0"/>
</linearGradient>
<linearGradient id="tint" x2=".3" y2="1"><stop stop-color="#e4fbff" stop-opacity=".26"/><stop offset=".45" stop-color="#83d9ff" stop-opacity="0"/><stop offset="1" stop-color="#104d98" stop-opacity=".15"/></linearGradient>
<radialGradient id="dot"><stop stop-color="#fff"/><stop offset=".08" stop-color="#e0ffff"/><stop offset=".35" stop-color="#49d8ff" stop-opacity=".65"/><stop offset="1" stop-color="#288cff" stop-opacity="0"/></radialGradient>
<linearGradient id="metal" x2="0" y2="1"><stop stop-color="#faf4db"/><stop offset=".28" stop-color="#91afc9"/><stop offset=".49" stop-color="#526887"/><stop offset=".73" stop-color="#122147"/><stop offset="1" stop-color="#668cc3"/></linearGradient>
<linearGradient id="foil" x2=".5" y2="1"><stop stop-color="#558fe0"/><stop offset=".38" stop-color="#1c417a"/><stop offset=".8" stop-color="#0e1e44"/><stop offset="1" stop-color="#345684"/></linearGradient>
<pattern id="silicon" patternUnits="userSpaceOnUse" width="8" height="7"><path d="M8 0H0V7" fill="none" stroke="#9ec2df" stroke-width=".65" opacity=".84"/></pattern>
<g id="wing">
<path d="M21 0H133" stroke="#94c3e8" stroke-width="1.5"/>
<path d="M26 -13V13M31 -24L24 0L31 24" fill="none" stroke="#fff3d3" stroke-width="1"/>
<g transform="translate(32 -29)"><rect width="96" height="58" fill="url(#foil)" stroke="#90b2d8" stroke-width=".9"/>
<rect width="96" height="58" fill="url(#silicon)"/><path d="M0 0H96M0 29H96M32 0V58M64 0V58" stroke="#b5d7ec" stroke-width="1.15"/>
<path d="M0 30H96M33 0V58M65 0V58" stroke="#020915" stroke-width="1.4"/>
<path d="M0 0H97" stroke="#fff1c9" stroke-width="1.3"/></g>
</g>
<g id="spark">
<circle r="15" fill="url(#dot)"/><path d="M-12 0L-.9 -.7L0 -12L.9 -.7L12 0L.9 .7L0 12L-.9 .7Z" fill="#f1ffff"/>
</g>
<filter id="blur" x="-20%" y="-100%" width="140%" height="300%"><feGaussianBlur stdDeviation="5"/></filter>
</defs>"""


def craft():
    """Solar arrays, bus, radiators and antennae on a single moving frame."""
    return """
<g class="satellite">
<g transform="translate(984 82) rotate(17) skewX(-10) scale(1.03 .83)">
<use href="#wing"/><use href="#wing" transform="scale(-1 1)"/>
<g stroke="#0b1d33" stroke-width="1.25">
<rect x="-10" y="-46" width="20" height="82" rx="5" fill="url(#metal)"/>
<rect x="-25" y="-14" width="50" height="28" rx="4" fill="url(#metal)"/>
<rect x="-13" y="-16" width="27" height="32" rx="3" fill="url(#metal)"/>
<path d="M-8 -44L-14 -52H14L8 -44Z" fill="#a8bcdb"/>
<path d="M-7 -53H7V-58H-7Z" fill="#42679c"/>
<path d="M-9 34L-12 42H12L9 34Z" fill="#283f63"/>
<circle r="10.6" fill="#799abc"/><circle r="8.7" fill="#172b4a"/><circle r="5" fill="#05101e"/>
</g>
<path d="M0 -57V-72M-15 -10L-23 -32H-34M9 28L36 47M18 -9V-32H26" fill="none" stroke="#98b8dc"/>
<path d="M-10 -33H10M-11 -23H11M-15 -10H-23M16 -10H23M-9 23H9" stroke="#e3d3b2" stroke-width="3"/>
<path d="M-10 -36H10M-8 -20H8M-9 26H8" stroke="#874b18" stroke-width="2"/>
<path d="M-11 3A11 11 0 0 1 10 -5" fill="none" stroke="#fcfdd5" stroke-width="1.7"/>
<path d="M-127 -29H-74" stroke="#f4faff" stroke-width="1.4"/>
<use href="#spark" class="star" transform="translate(-127 -29) scale(.95)"/>
<circle cx="36" cy="47" r="2.3" fill="#ff8751" class="star"/>
</g></g>"""


def horizon(x):
    return 118 + ((x - 814) ** 2 / 6700)


def world(weeks):
    rng = Random(2102)
    out = ['<rect width="1200" height="538" fill="url(#atmosphere)"/>']
    add = out.append
    for n in range(6):
        stars = ""
        for _ in range(112):
            x, y = rng.randrange(1200), rng.randrange(247)
            if x < 470 and y < 134 and rng.random() < 0.85:
                continue
            stars += f"M{x} {y}h.1"
        add(
            f'<path d="{stars}" stroke="#d6f1ff" opacity="{0.26 + n * 0.11:.2f}" stroke-width="{0.45 + 0.24 * n:.2f}" stroke-linecap="round"/>'
        )
    for i, (x, y, k) in enumerate(
        (
            (61, 149, 0.52),
            (521, 66, 0.54),
            (611, 26, 0.33),
            (412, 23, 0.38),
            (1131, 31, 0.92),
            (769, 51, 0.35),
            (219, 155, 0.28),
        )
    ):
        add(
            f'<use href="#spark" class="star" style="animation-delay:-{i * 0.62:.2f}s" transform="translate({x} {y}) scale({k})"/>'
        )
    add(
        '<g class="trail" opacity="0"><path d="M-90 106L0 101" stroke="url(#glare)"/><use href="#spark" transform="translate(0 101) scale(.4)"/></g>'
    )
    arc = f"M-10 {horizon(-10):.2f} Q600 {horizon(-10) - 1220 * 824 / 6700:.2f} 1210 {horizon(1210):.2f}"
    add('<ellipse cx="755" cy="145" rx="544" ry="151" fill="url(#haze)"/>')
    add(
        f'<path d="{arc}" fill="none" stroke="url(#glare)" opacity=".5" stroke-width="13" filter="url(#blur)"/>'
    )
    add(f'<path d="{arc}V239H-10Z" fill="url(#planet)"/>')
    # Illuminated atmosphere and an original field of night lights below its rim.
    for i in range(8):
        trace = ""
        for _ in range(65):
            x = rng.randint(150, 1194)
            y = horizon(x) + rng.uniform(3, 68)
            trace += f"M{x} {y:.1f}l{rng.randrange(2, 35)} {(x - 814) / 202:.1f}"
        add(
            f'<path d="{trace}" stroke="#82cffa" opacity=".15" stroke-width="{0.4 + i * 0.18:.2f}"/>'
        )
    for color, width in (("#bae6ff", 1.1), ("#ffce8c", 1.5), ("#fff2be", 0.86)):
        lights = ""
        for x0, y0 in [
            (262, 19),
            (363, 31),
            (408, 19),
            (507, 25),
            (612, 36),
            (765, 15),
            (845, 27),
            (927, 24),
            (955, 36),
            (1109, 15),
        ]:
            for j in range(33):
                x = rng.gauss(x0, 26)
                y = horizon(x) + y0 + rng.gauss(0, 5)
                lights += f"M{x:.0f} {y:.0f}h{rng.choice([0.2, 0.6, 1, 2])}"
        add(
            f'<path d="{lights}" stroke="{color}" stroke-width="{width}" stroke-linecap="round" opacity=".72"/>'
        )
    add(f'<path d="{arc}" fill="none" stroke="url(#glare)" stroke-width="2.6"/>')
    add(
        '<rect y="114" width="1200" height="115" fill="url(#night)"/><rect y="229" width="1200" height="182" fill="#020817"/>'
    )
    # One beam above each week. Preserve a dark empty sky when there is no activity.
    peak = max(max(weeks), 1)
    for index, total in enumerate(weeks):
        if not total:
            continue
        x = 80 + index * 1065 / (len(weeks) - 1)
        y = horizon(x) + 7
        length = 48 * total / peak
        add(
            f'<path class="beacon" data-week="{index}" data-total="{total}" style="animation-delay:-{index % 13 * 0.24:.2f}s" d="M{x:.1f} {y:.1f}v-{length:.1f}" stroke="#8cddff" stroke-width="1.3" opacity=".54"/>'
        )
        if total >= peak * 0.52:
            add(
                f'<use href="#spark" transform="translate({x:.1f} {y - length:.1f}) scale(.37)"/>'
            )
    add("""<g class="beacon">
<ellipse cx="690" cy="121" rx="197" ry="106" fill="url(#sun)"/>
<ellipse cx="690" cy="121" rx="176" ry="14" fill="url(#sun)"/>
<ellipse cx="690" cy="121" rx="55" ry="3" fill="#fff"/>
<path d="M473 130L910 109" stroke="url(#glare)" stroke-width="1.6"/>
<use href="#spark" transform="translate(690 121) scale(2.4)"/>
</g>""")
    add(craft())
    return "".join(out)


def render(data):
    days = data["days"]
    start = date.fromisoformat(days[0]["date"])
    first = start - timedelta(days=(start.weekday() + 1) % 7)
    end = date.fromisoformat(days[-1]["date"])
    count = max(2, (end - first).days // 7 + 1)
    x0, y0 = 80, 255
    pitch = 1065 / (count - 1)
    weeks = [0] * count
    cells, labels, stars, clip = [], [], [], []
    previous = -4
    for day in days:
        when = date.fromisoformat(day["date"])
        value = day["count"]
        col, row = divmod((when - first).days, 7)
        weeks[col] += value
        x = x0 + col * pitch
        y = y0 + row * 21
        if when.day == 1 and col - previous >= 3:
            labels.append(
                f'<text x="{x - 8:.1f}" y="229" class="mono">{MONTHS[when.month - 1]}</text>'
            )
            previous = col
        tone = max(i for i, b in enumerate(BINS) if value >= b)
        size = 16
        color = COLORS[tone]
        lift = 1 + tone * 0.9
        dx, dy = x - size / 2, y - size / 2
        tile = f'x="{dx:.1f}" y="{dy}" width="{size}" height="{size}" rx="3"'
        cells.append(
            f'<g class="day" data-date="{when}" data-count="{value}" data-level="{tone}"><title>{when} · {value:,} contributions</title>'
            f'<rect x="{dx:.1f}" y="{dy + lift:.1f}" width="16" height="16" rx="3" fill="{color}" opacity=".5"/>'
            f'<rect {tile} fill="{color}"/>'
            f'<rect {tile} fill="url(#tint)"/></g>'
        )
        clip.append(f"M{dx:.1f} {dy}h16v16h-16Z")
        if tone == 5:
            stars.append(
                f'<use href="#spark" class="star" style="animation-delay:-{row * 0.6:.1f}s" transform="translate({x:.1f} {y}) scale(1.33)"/>'
            )
        elif tone == 4:
            stars.append(
                f'<circle cx="{x:.1f}" cy="{y}" r="14" fill="url(#dot)" opacity=".42"/>'
            )
    total = data["total_contributions"]
    title = escape(f"{data['username']} · {total:,} contributions · {start} to {end}")
    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="title desc">',
        f'<title id="title">{title}</title>',
        '<desc id="desc">A satellite above Earth and the GitHub activity calendar. Brighter tiles indicate more contributions. Each column corresponds to a week beginning Sunday.</desc>',
        STYLE,
        DEFS,
        world(weeks),
    ]
    add = out.append
    add(
        f'<text x="40" y="93" style="font-family:Georgia,serif;font-size:78px;letter-spacing:-3px">{total:,}</text>'
    )
    add(
        f'<text x="{56 + len(f"{total:,}") * 38}" y="89" style="font-size:28px;letter-spacing:-.4px">contributions</text>'
    )
    add(
        f'<text x="45" y="125" class="mono" style="font-size:17px">{start:%Y.%m.%d}  –  {end:%Y.%m.%d} UTC</text>'
    )
    add('<path d="M41 201H1159" stroke="#b2deff" opacity=".13"/>')
    out.extend(labels)
    for i, label in [(1, "M"), (3, "W"), (5, "F")]:
        add(f'<text x="43" y="{y0 + i * 21 + 6}" class="mono">{label}</text>')
    out.extend(cells)
    out.extend(stars)
    add(f'<clipPath id="tiles"><path d="{"".join(clip)}"/></clipPath>')
    add(
        '<g clip-path="url(#tiles)"><rect class="scan" x="-120" y="239" width="115" height="164" fill="url(#sweep)"/></g>'
    )
    add(
        '<text x="44" y="432" class="mono" style="font-size:14px">Daily contributions</text>'
    )
    for j, threshold in enumerate(BINS):
        x = 765 + j * 68
        label = str(threshold) + ("+" if threshold else "")
        add(
            f'<rect x="{x}" y="419" width="13" height="13" rx="2.5" fill="{COLORS[j]}"/>'
        )
        add(
            f'<text x="{x + 20}" y="431" class="mono" style="font-size:14px">{label}</text>'
        )
    add('<path d="M42 451H1158" stroke="#203856"/>')
    for i, (value, caption) in enumerate(
        [
            (data["active_days"], "active days"),
            (data["current_streak"], "day streak"),
            (data["longest_streak"], "longest streak"),
            (data["best_day"]["count"], "peak in a day"),
        ]
    ):
        x = (44, 332, 604, 922)[i]
        add(
            f'<text x="{x}" y="505" class="number">{value:,}<tspan dx="11" dy="-3" class="dim" style="font-weight:400;letter-spacing:0">{caption}</tspan></text>'
        )
    return "\n".join(out) + "\n</svg>\n"


if __name__ == "__main__":
    payload = json.loads((ROOT / "data/contributions.json").read_text())
    (ROOT / "contrib-heatmap.svg").write_text(render(payload))
