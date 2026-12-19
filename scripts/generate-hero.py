#!/usr/bin/env python3
"""Generate the personal GitHub profile hero SVGs (dark + light).

The hero is pure SVG + CSS animation (no JavaScript, no external assets).
Edit the palettes below and rerun:

    python3 scripts/generate-hero.py
"""

from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets"

DARK = {
    "BG": "#0A0A0C",
    "BG2": "#111018",
    "BORDER": "#2A2732",
    "GRID": "#8B5CF6",
    "GRID_OP": "0.15",
    "GLOW": "#8B5CF6",
    "NAME1": "#F8FAFC",
    "NAME2": "#DCD4F7",
    "HANDLE": "#F1EEFA",
    "SUBTLE": "#8F8A9E",
    "TAGLINE": "#C9C4D8",
    "ACCENT": "#8B5CF6",
    "ACCENT2": "#A78BFA",
    "UNDERLINE2": "#A78BFA",
    "PILL_BG": "#141319",
    "PILL_STROKE": "#46386B",
    "PILL_TEXT": "#D6C9FA",
    "CHIP_BG": "#141319",
    "CHIP_STROKE": "#2E2A3A",
    "CHIP_TEXT": "#CFC8E3",
    "NODE": "#A78BFA",
    "LINE": "#8B5CF6",
    "LINE_OP": "0.46",
    "RING": "#8B5CF6",
    "SHADOW_RGBA": "139,92,246,0.45",
}

LIGHT = {
    "BG": "#FBFAF7",
    "BG2": "#F5F1FF",
    "BORDER": "#E4DDF1",
    "GRID": "#8B5CF6",
    "GRID_OP": "0.12",
    "GLOW": "#8B5CF6",
    "NAME1": "#17141F",
    "NAME2": "#3B2A6B",
    "HANDLE": "#1D182B",
    "SUBTLE": "#7A7389",
    "TAGLINE": "#4D465C",
    "ACCENT": "#7C3AED",
    "ACCENT2": "#7C3AED",
    "UNDERLINE2": "#A78BFA",
    "PILL_BG": "#F4EFFF",
    "PILL_STROKE": "#D8C9FA",
    "PILL_TEXT": "#5B34C9",
    "CHIP_BG": "#F5F2FB",
    "CHIP_STROKE": "#E1D8F0",
    "CHIP_TEXT": "#51456B",
    "NODE": "#7C3AED",
    "LINE": "#7C3AED",
    "LINE_OP": "0.28",
    "RING": "#7C3AED",
    "SHADOW_RGBA": "124,58,237,0.28",
}

TEMPLATE = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 920 300" width="920" height="300" role="img" aria-labelledby="hero-title hero-desc" font-family="Helvetica, Arial, 'Noto Sans', 'Segoe UI', sans-serif">
  <title id="hero-title">Yufei Li — @yufeiminds</title>
  <desc id="hero-desc">Animated profile header for Yufei Li (@yufeiminds), AAIF Shenzhen Co-Organizer. Developer tools for the AI era.</desc>
  <style>
    .grid-drift {{ animation: gridDrift 14s linear infinite; }}
    @keyframes gridDrift {{ from {{ transform: translate(0, 0); }} to {{ transform: translate(32px, 32px); }} }}
    .glow {{ transform-origin: 760px 72px; animation: glowPulse 6s ease-in-out infinite alternate; }}
    @keyframes glowPulse {{ from {{ opacity: .62; transform: scale(.94); }} to {{ opacity: 1; transform: scale(1.06); }} }}
    .emblem {{ animation: emblemFloat 5.8s ease-in-out infinite; }}
    .emblem .badge {{ filter: drop-shadow(0 7px 18px rgba(__SHADOW_RGBA__)); }}
    @keyframes emblemFloat {{ 0%, 100% {{ transform: translateY(0); }} 50% {{ transform: translateY(-3px); }} }}
    .fade-in {{ animation: fadeUp .8s cubic-bezier(.2, .8, .2, 1) both; }}
    .d1 {{ animation-delay: .10s; }}
    .d2 {{ animation-delay: .22s; }}
    .d3 {{ animation-delay: .50s; }}
    .d4 {{ animation-delay: .68s; }}
    @keyframes fadeUp {{ from {{ opacity: 0; transform: translateY(12px); }} to {{ opacity: 1; transform: translateY(0); }} }}
    .underline {{ transform-box: fill-box; transform-origin: left center; animation: underlineGrow .9s .35s cubic-bezier(.2, .8, .2, 1) both; }}
    @keyframes underlineGrow {{ from {{ transform: scaleX(0); }} to {{ transform: scaleX(1); }} }}
    .caret {{ animation: blink 1.05s steps(1) infinite; }}
    @keyframes blink {{ 50% {{ opacity: 0; }} }}
    .pulse-dot {{ transform-box: fill-box; transform-origin: center; animation: dotPulse 2.4s ease-out infinite; }}
    @keyframes dotPulse {{ 0% {{ opacity: 1; transform: scale(1); }} 70% {{ opacity: .35; transform: scale(1.9); }} 100% {{ opacity: .35; transform: scale(1); }} }}
    .orbit-slow {{ transform-origin: 752px 176px; animation: orbitSpin 46s linear infinite; }}
    @keyframes orbitSpin {{ to {{ transform: rotate(360deg); }} }}
    .dash {{ animation: dashMove 18s linear infinite; }}
    @keyframes dashMove {{ to {{ stroke-dashoffset: -240; }} }}
    .node {{ transform-box: fill-box; transform-origin: center; animation: nodePulse 4.2s ease-in-out infinite; }}
    .n1 {{ animation-delay: 0s; }}
    .n2 {{ animation-delay: -1.4s; }}
    .n3 {{ animation-delay: -2.6s; }}
    .n0 {{ animation-delay: -.7s; }}
    @keyframes nodePulse {{ 0%, 100% {{ opacity: .55; transform: scale(.9); }} 50% {{ opacity: 1; transform: scale(1.15); }} }}
    .ring {{ transform-box: fill-box; transform-origin: center; animation: ringOut 4.2s ease-out infinite; }}
    @keyframes ringOut {{ 0% {{ opacity: .55; transform: scale(.65); }} 100% {{ opacity: 0; transform: scale(2); }} }}
    @media (prefers-reduced-motion: reduce) {{ * {{ animation: none !important; }} }}
  </style>
  <defs>
    <clipPath id="card-clip"><rect width="920" height="300" rx="18"/></clipPath>
    <linearGradient id="bg-grad" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="__BG__"/>
      <stop offset="1" stop-color="__BG2__"/>
    </linearGradient>
    <radialGradient id="violet-glow" cx="50%" cy="50%" r="50%">
      <stop offset="0" stop-color="__GLOW__" stop-opacity=".72"/>
      <stop offset="1" stop-color="__GLOW__" stop-opacity="0"/>
    </radialGradient>
    <pattern id="tech-grid" width="32" height="32" patternUnits="userSpaceOnUse">
      <path d="M32 0H0V32" fill="none" stroke="__GRID__" stroke-width="1"/>
    </pattern>
    <linearGradient id="badge-grad" x1="0" y1="0" x2="52" y2="52" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="#B59CFF"/>
      <stop offset="0.52" stop-color="__ACCENT__"/>
      <stop offset="1" stop-color="#5B21B6"/>
    </linearGradient>
    <linearGradient id="name-grad" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="__NAME1__"/>
      <stop offset="1" stop-color="__NAME2__"/>
    </linearGradient>
    <linearGradient id="underline-grad" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="__ACCENT__"/>
      <stop offset="1" stop-color="__UNDERLINE2__" stop-opacity="0"/>
    </linearGradient>
  </defs>

  <g clip-path="url(#card-clip)">
    <rect width="920" height="300" fill="url(#bg-grad)"/>
    <g class="grid-drift">
      <rect x="-64" y="-64" width="1100" height="440" fill="url(#tech-grid)" opacity="__GRID_OP__"/>
    </g>
    <circle class="glow" cx="760" cy="72" r="205" fill="url(#violet-glow)"/>
    <circle cx="64" cy="276" r="140" fill="url(#violet-glow)" opacity=".28"/>
  </g>

  <!-- Personal node constellation -->
  <g clip-path="url(#card-clip)" fill="none">
    <g class="orbit-slow">
      <ellipse cx="752" cy="176" rx="96" ry="36" transform="rotate(-18 752 176)" stroke="__LINE__" stroke-opacity="__LINE_OP__" stroke-width="1" stroke-dasharray="3 7"/>
      <ellipse cx="752" cy="176" rx="74" ry="54" transform="rotate(24 752 176)" stroke="__LINE__" stroke-opacity=".22" stroke-width="1"/>
    </g>
    <g stroke="__LINE__" stroke-opacity="__LINE_OP__" stroke-width="1">
      <path class="dash" d="M610 150 L676 118 L752 176 L830 140 L862 212 L782 248 L676 230 Z" stroke-dasharray="4 8"/>
      <path d="M610 150 L676 230 M752 176 L782 248 M676 118 L752 176 M830 140 L782 248" opacity=".65"/>
    </g>
    <circle class="ring" cx="752" cy="176" r="15" stroke="__RING__" stroke-opacity=".5"/>
    <g fill="__NODE__">
      <circle class="node n1" cx="610" cy="150" r="4.5"/>
      <circle class="node n2" cx="676" cy="118" r="3.5"/>
      <circle class="node n0" cx="752" cy="176" r="7"/>
      <circle class="node n3" cx="830" cy="140" r="4"/>
      <circle class="node n2" cx="862" cy="212" r="3.5"/>
      <circle class="node n1" cx="782" cy="248" r="4.5"/>
      <circle class="node n3" cx="676" cy="230" r="3.5"/>
    </g>
  </g>

  <!-- Personal mark + handle -->
  <g class="fade-in d1">
    <g class="emblem">
      <rect class="badge" x="54" y="42" width="52" height="52" rx="15" fill="url(#badge-grad)"/>
      <path d="M69 55 L80 69 L91 55" fill="none" stroke="#FFFFFF" stroke-width="4.2" stroke-linecap="round" stroke-linejoin="round"/>
      <path d="M80 69 V79" fill="none" stroke="#FFFFFF" stroke-width="4.2" stroke-linecap="round"/>
      <circle cx="80" cy="85" r="3.2" fill="#FFFFFF"/>
    </g>
    <text x="122" y="63" font-size="18" font-weight="650" fill="__HANDLE__" letter-spacing=".2">@yufeiminds</text>
    <text x="122" y="83" font-size="10.2" font-weight="600" fill="__SUBTLE__" letter-spacing="2.1">SOFTWARE ENGINEER · DEVELOPER TOOLS</text>
  </g>

  <!-- AAIF Shenzhen status pill -->
  <g class="fade-in d2">
    <rect x="636" y="49" width="230" height="34" rx="17" fill="__PILL_BG__" stroke="__PILL_STROKE__"/>
    <circle class="pulse-dot" cx="655" cy="66" r="3.4" fill="__ACCENT2__"/>
    <text x="667" y="70.5" font-size="11.5" font-weight="600" fill="__PILL_TEXT__" letter-spacing=".1">AAIF Shenzhen Co-Organizer</text>
  </g>

  <!-- Name + tagline -->
  <g class="fade-in d2">
    <text x="54" y="177" font-size="62" font-weight="700" fill="url(#name-grad)" letter-spacing="-1.8">Yufei Li</text>
    <rect class="underline" x="56" y="191" width="122" height="4" rx="2" fill="url(#underline-grad)"/>
  </g>
  <text class="fade-in d3" x="56" y="232" font-size="19" font-weight="450" fill="__TAGLINE__">Developer tools for the AI era<tspan class="caret" fill="__ACCENT2__"> ▍</tspan></text>

  <!-- Focus chips -->
  <g class="fade-in d4">
    <g transform="translate(56, 252)">
      <rect width="131" height="30" rx="8" fill="__CHIP_BG__" stroke="__CHIP_STROKE__"/>
      <text x="14" y="19.5" font-size="12.5" font-weight="500" fill="__CHIP_TEXT__">Developer tools</text>
    </g>
    <g transform="translate(197, 252)">
      <rect width="96" height="30" rx="8" fill="__CHIP_BG__" stroke="__CHIP_STROKE__"/>
      <text x="14" y="19.5" font-size="12.5" font-weight="500" fill="__CHIP_TEXT__">Agentic AI</text>
    </g>
    <g transform="translate(303, 252)">
      <rect width="166" height="30" rx="8" fill="__CHIP_BG__" stroke="__CHIP_STROKE__"/>
      <text x="14" y="19.5" font-size="12.5" font-weight="500" fill="__CHIP_TEXT__">Platform engineering</text>
    </g>
  </g>

  <rect x=".5" y=".5" width="919" height="299" rx="17.5" fill="none" stroke="__BORDER__"/>
</svg>
"""


def render(palette: dict) -> str:
    svg = TEMPLATE
    for key, value in palette.items():
        svg = svg.replace(f"__{key}__", value)
    return svg


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "hero-dark.svg").write_text(render(DARK), encoding="utf-8")
    (OUT / "hero-light.svg").write_text(render(LIGHT), encoding="utf-8")
    print("wrote", OUT / "hero-dark.svg")
    print("wrote", OUT / "hero-light.svg")


if __name__ == "__main__":
    main()
