"""A quiet, responsive profile signature built from the public contribution calendar."""

import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
NAME = "Junhee Kim"
ROLE = "Co-founder at PASCAL"
LABEL = f"{NAME} · {ROLE}. 김준희의 지난 1년 GitHub 기여 파형"


def envelope(data):
    """Split each chronological week into two bins without losing the last day."""
    counts = [row["count"] for row in data["days"]]
    if not 365 <= len(counts) <= 371 or any(
        type(n) is not int or n < 0 for n in counts
    ):
        raise ValueError("Expected a year of nonnegative daily counts")
    return [
        sum(counts[i : i + length])
        for start in range(0, len(counts), 7)
        for i, length in ((start, 3), (start + 3, 4))
        if i < len(counts)
    ]


def levels(values, steps=30):
    """Smooth neighboring activity samples into the amplitude of the linework."""
    samples = []
    for point in range(steps + 1):
        x = point / steps
        weights = [
            math.exp(-0.5 * ((x - j / (len(values) - 1)) / 0.035) ** 2)
            for j in range(len(values))
        ]
        samples.append(sum(w * v for w, v in zip(weights, values)) / sum(weights))
    maximum = max(samples) or 1
    return [
        (
            i / steps,
            math.sin(math.pi * i / steps) ** 1.18
            * (0.21 + 0.79 * (v / maximum) ** 0.8),
        )
        for i, v in enumerate(samples)
    ]


def contour(samples, strand, time):
    """A strand of a moving ribbon. The endpoints remain fixed on the baseline."""
    t = strand
    knots = []
    for x, height in samples:
        phase = math.tau * time
        swell = 0.71 * math.sin(phase + 2.7 * x - 1.6 * t)
        front = math.sin(2.8 * math.pi * x - 3.2 * t + 0.6 + swell)
        fold = 0.19 * math.sin(
            6.2 * math.pi * x - 6 * t + 1.1 * math.sin(phase + 4 * x)
        )
        y = 58 * height * (front + fold + 0.55 * (t - 0.5))
        knots.append(round(2 * y))
    # Midpoint quadratic splines; store half-pixels as integers in path data.
    curve = ["M0 0Q"]
    for i in range(1, len(knots) - 1):
        curve.append(
            f"{13 * i} {knots[i]} {13 * i + 6.5} {round((knots[i] + knots[i + 1]) / 2)}"
        )
    curve.append("T390 0")
    return " ".join(curve)


def render(data, *, small=False, animated=True):
    values = envelope(data)
    samples = levels(values)
    width, height = (400, 224) if small else (800, 204)
    x = 200 if small else 42
    anchor = "middle" if small else "start"
    name_size = 38 if small else 50
    baseline = 57 if small else 103
    role_y = 86 if small else 135
    role_width = 177 if small else 188
    role_x = (width - role_width - 19) // 2 if small else x + 2
    arrow_x = role_x + role_width + 9
    transform = (
        "translate(44 157) scale(.8 .34)" if small else "translate(365 99) scale(1 .5)"
    )
    lines = []
    count = 16 if small else 22
    for index in range(count):
        t = index / (count - 1)
        knots = [contour(samples, t, 0)]
        if animated:
            knots.extend(contour(samples, t, k / 8) for k in range(1, 8))
            knots.append(knots[0])
        line = f'<path d="{knots[0]}">'
        if animated:
            line += f'<animate attributeName="d" dur="12s" repeatCount="indefinite" values="{";".join(knots)}"/>'
        lines.append(line + "</path>")
    curves = "\n    ".join(lines)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-label="{LABEL}">
  <rect width="100%" height="100%" fill="#ffffff"/>
  <g font-family="Helvetica Neue, Helvetica, Arial, sans-serif" fill="#101010">
    <text x="{x}" y="{baseline}" text-anchor="{anchor}" font-size="{name_size}" font-weight="500" letter-spacing="{-name_size * 0.043:.2f}">{NAME}</text>
    <text x="{role_x}" y="{role_y}" fill="#626262" font-size="{17 if small else 18}" textLength="{role_width}" lengthAdjust="spacingAndGlyphs">Co-founder at <tspan font-weight="500" fill="#161616">PASCAL</tspan></text>
    <path transform="translate({arrow_x} {role_y - 10})" d="M0 10L10 0M1 0H10V9" stroke="#161616" fill="none" stroke-width="1.45"/>
  </g>
  <g transform="{transform}" data-envelope="{" ".join(map(str, values))}" fill="none" stroke="#171717" stroke-width="{1.65 if small else 1.28}" stroke-linecap="round">
    {curves}
  </g>
</svg>
"""


if __name__ == "__main__":
    calendar = json.loads(
        (ROOT / "data/contributions.json").read_text(encoding="utf-8")
    )
    for small in (True, False):
        for animated in (True, False):
            suffix = ("-mobile" if small else "") + ("" if animated else "-still")
            (ROOT / "assets" / f"monochrome{suffix}.svg").write_text(
                render(calendar, small=small, animated=animated), encoding="utf-8"
            )
