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


def render(data, *, small=False, animated=True):
    values = envelope(data)
    peak = max(values) or 1
    width, height = (400, 208) if small else (800, 184)
    left, y, span, maximum = (43, 145, 314, 37) if small else (363, 92, 406, 56)
    x = width // 2 if small else 27
    name_size = 39 if small else 51
    baseline = 57 if small else 91
    role_y = 84 if small else 125
    role_width = 178 if small else 201
    role_x = (width - role_width - 19) // 2 if small else x + 2
    arrow_x = role_x + role_width + 9
    styles = """
    svg {color:#15191e}
    .role {fill:#57616c}
    .sweep {color:#059d74}
    @media (prefers-color-scheme:dark) {
      svg {color:#f0f3f6}
      .role {fill:#a7b0ba}
      .sweep {color:#4ee2ac}
    }
    """
    if animated:
        styles = (
            styles.rstrip()
            + f"""
    @keyframes scan {{
      from {{transform:translateX(-70px)}}
      to {{transform:translateX({span + 70}px)}}
    }}
    @media (prefers-reduced-motion:no-preference) {{
      .play {{animation:scan 9s linear infinite;animation-delay:-3s}}
    }}
    """
        )
    bars = []
    for i, value in enumerate(values):
        px = round(span * i / (len(values) - 1), 2)
        # A quiet day stays close to the midline. Peaks keep their relative amplitude.
        h = round(max(0.14, maximum * math.pow(value / peak, 0.95)), 2)
        bars.append(f'<path data-count="{value}" d="M{px} {-h}V{h}"/>')
    anchor = "middle" if small else "start"
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-label="{LABEL}">
  <style>{styles}</style>
  <defs>
    <g id="wave" stroke="currentColor" fill="none" stroke-linecap="round" stroke-width="{1.65 if small else 2.1}">
      {"".join(bars)}
    </g>
    <clipPath id="bounds"><rect x="-2" y="-64" width="{span + 4}" height="128"/></clipPath>
    <linearGradient id="fade">
      <stop stop-color="white" stop-opacity="0"/>
      <stop offset=".57" stop-color="white"/>
      <stop offset=".76" stop-color="white"/>
      <stop offset="1" stop-color="white" stop-opacity="0"/>
    </linearGradient>
    <mask id="spot" maskUnits="userSpaceOnUse" x="-3" y="-64" width="{span + 6}" height="128">
      <rect class="play" transform="translate({span * 0.36:.1f} 0)" x="-62" y="-64" width="90" height="128" fill="url(#fade)"/>
    </mask>
  </defs>
  <g font-family="Helvetica Neue, Helvetica, Arial, sans-serif" fill="currentColor">
    <text x="{x}" y="{baseline}" text-anchor="{anchor}" font-size="{name_size}" font-weight="700" letter-spacing="{-name_size * 0.036:.2f}">{NAME}</text>
    <text class="role" x="{role_x}" y="{role_y}" font-size="{17 if small else 19}" textLength="{role_width}" lengthAdjust="spacingAndGlyphs">Co-founder at <tspan font-weight="600">PASCAL</tspan></text>
    <path transform="translate({arrow_x} {role_y - 11})" d="M0 10L10 0M1 0H10V9" stroke="currentColor" opacity=".72" fill="none" stroke-width="1.6"/>
  </g>
  <g transform="translate({left} {y})" clip-path="url(#bounds)">
    <use href="#wave" opacity=".84"/>
    <use href="#wave" class="sweep" mask="url(#spot)"/>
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
            (ROOT / "assets" / f"signature{suffix}.svg").write_text(
                render(calendar, small=small, animated=animated), encoding="utf-8"
            )
