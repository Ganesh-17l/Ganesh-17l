#!/usr/bin/env python3
"""
Generate bright, light-mode Maker Studio & Vibe Coding SVGs for Ganesh-17l's
GitHub profile repository and validate every output with xml.etree.ElementTree.
"""

from __future__ import annotations

from pathlib import Path
from xml.sax.saxutils import escape
import xml.etree.ElementTree as ET

# Light-mode warm porcelain studio palette
PORCELAIN = "#FAF7F2"
WHITE = "#FFFFFF"
BORDER = "#EAE1D8"
BORDER_WARM = "#E8DFD5"
INK = "#1C1917"
MUTED = "#57504B"
SUBTLE = "#8B8077"

CORAL = "#F06449"
CORAL_SOFT = "#FFE9E2"
CORAL_DEEP = "#D94E34"
COBALT = "#2563EB"
MINT = "#0D9488"
MARIGOLD = "#EAB308"
AMBER_DEEP = "#D97706"
VIOLET = "#7C3AED"

SANS = "'Plus Jakarta Sans', 'Inter', 'SF Pro Display', -apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"
MONO = "'JetBrains Mono', 'SFMono-Regular', Consolas, Menlo, monospace"


def render_studio_hero() -> str:
    tags = [
        ("Vibe Coding", CORAL),
        ("3D & Shaders", COBALT),
        ("Android GPU", MINT),
        ("Java & React", MARIGOLD),
    ]
    tag_nodes = []
    tx = 44
    for label, dot in tags:
        w = int(len(label) * 6.5 + 34)
        tag_nodes.append(
            f'  <rect x="{tx}" y="228" width="{w}" height="30" rx="15" fill="#EBE2D8" opacity="0.65" />\n'
            f'  <rect x="{tx}" y="226" width="{w}" height="30" rx="15" fill="{WHITE}" stroke="#E6DDD3" stroke-width="1" />\n'
            f'  <circle cx="{tx + 14}" cy="241" r="3.4" fill="{dot}" />\n'
            f'  <text x="{tx + 24}" y="245" font-family="{SANS}" font-size="11.2" font-weight="600" fill="{INK}">{escape(label)}</text>'
        )
        tx += w + 9
    tags_svg = "\n".join(tag_nodes)

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="920" height="295" viewBox="0 0 920 295" role="img" aria-label="Hey, I'm Ganesh — Creative Builder &amp; Vibe Coder">
  <defs>
    <clipPath id="artboard-clip">
      <rect x="0.75" y="0.75" width="918.5" height="293.5" rx="24" />
    </clipPath>
    <pattern id="studio-dots" width="20" height="20" patternUnits="userSpaceOnUse">
      <circle cx="10" cy="10" r="1.05" fill="#DFD5CA" opacity="0.62" />
    </pattern>
    <radialGradient id="wash-peach" cx="0.80" cy="0.24" r="0.46">
      <stop offset="0%" stop-color="#FFD4C4" stop-opacity="0.56" />
      <stop offset="65%" stop-color="#FFEBE2" stop-opacity="0.22" />
      <stop offset="100%" stop-color="{PORCELAIN}" stop-opacity="0" />
    </radialGradient>
    <radialGradient id="wash-mint" cx="0.16" cy="0.88" r="0.44">
      <stop offset="0%" stop-color="#C8F2E7" stop-opacity="0.50" />
      <stop offset="55%" stop-color="#DCEBFF" stop-opacity="0.26" />
      <stop offset="100%" stop-color="{PORCELAIN}" stop-opacity="0" />
    </radialGradient>
    <linearGradient id="polaroid-print" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#FFA585" />
      <stop offset="55%" stop-color="#F06449" />
      <stop offset="100%" stop-color="#C94129" />
    </linearGradient>
    <filter id="artifact-shadow" x="-20%" y="-20%" width="140%" height="150%">
      <feDropShadow dx="0" dy="10" stdDeviation="12" flood-color="#47382F" flood-opacity="0.10" />
    </filter>
    <filter id="bubble-shadow" x="-15%" y="-25%" width="130%" height="165%">
      <feDropShadow dx="0" dy="7" stdDeviation="9" flood-color="#47382F" flood-opacity="0.09" />
    </filter>
    <style>
      @keyframes floatA {{
        0%, 100% {{ transform: translateY(0px); }}
        50% {{ transform: translateY(-5px); }}
      }}
      @keyframes floatB {{
        0%, 100% {{ transform: translateY(0px); }}
        50% {{ transform: translateY(4.5px); }}
      }}
      @keyframes floatC {{
        0%, 100% {{ transform: translateY(0px); }}
        50% {{ transform: translateY(-4px); }}
      }}
      @keyframes floatD {{
        0%, 100% {{ transform: translate(0px, 0px); }}
        50% {{ transform: translate(-3px, -4px); }}
      }}
      @keyframes caretBlink {{
        0%, 49% {{ opacity: 1; }}
        50%, 100% {{ opacity: 0; }}
      }}
      @keyframes ringPulse {{
        0% {{ transform: scale(0.75); opacity: 0.72; }}
        80% {{ transform: scale(1.9); opacity: 0; }}
        100% {{ transform: scale(1.9); opacity: 0; }}
      }}
      .fl-a {{ animation: floatA 5.4s ease-in-out infinite; }}
      .fl-b {{ animation: floatB 4.8s ease-in-out infinite; }}
      .fl-c {{ animation: floatC 4.2s ease-in-out infinite; }}
      .fl-d {{ animation: floatD 3.8s ease-in-out infinite; }}
      .caret {{ animation: caretBlink 1.05s steps(1, end) infinite; }}
      .cursor-ring {{
        transform-box: fill-box;
        transform-origin: center;
        animation: ringPulse 2.4s cubic-bezier(0.22, 1, 0.36, 1) infinite;
      }}
    </style>
  </defs>

  <!-- Artboard Base -->
  <g clip-path="url(#artboard-clip)">
    <rect x="0" y="0" width="920" height="295" fill="{PORCELAIN}" />
    <rect x="0" y="0" width="920" height="295" fill="url(#wash-peach)" />
    <rect x="0" y="0" width="920" height="295" fill="url(#wash-mint)" />
    <rect x="0" y="0" width="920" height="295" fill="url(#studio-dots)" />
  </g>
  <rect x="0.75" y="0.75" width="918.5" height="293.5" rx="24" fill="none" stroke="{BORDER_WARM}" stroke-width="1.5" />

  <!-- LEFT COLUMN: Expressive Human Copy -->
  <rect x="44" y="38" width="268" height="28" rx="14" fill="{CORAL_SOFT}" stroke="#F8CFC2" stroke-width="1" />
  <text x="178" y="55.5" text-anchor="middle" font-family="{MONO}" font-size="10.2" font-weight="700" letter-spacing="0.85" fill="{CORAL_DEEP}">&#x2726; CREATIVE BUILDER  &#x2022;  VIBE CODER</text>

  <text x="44" y="124" font-family="{SANS}" font-size="40" font-weight="800" letter-spacing="-1.1" fill="{INK}">Hey, I'm Ganesh.</text>
  <!-- Hand-drawn Coral Wavy Underline under "Ganesh." -->
  <path d="M222 134 C244 141, 266 129, 290 135 C314 141, 336 129, 360 135 C372 138, 382 135, 389 133" fill="none" stroke="{CORAL}" stroke-width="3.6" stroke-linecap="round" />

  <text x="44" y="168" font-family="{SANS}" font-size="14.5" font-weight="500" fill="{MUTED}">I build software that moves, glows, and feels alive &#x2014;</text>
  <text x="44" y="191" font-family="{SANS}" font-size="14.5" font-weight="400" fill="{MUTED}">blending vibe coding, 3D WebGL shaders, mobile motion &amp; backend craft.</text>

  <!-- Tactile Studio Pills -->
{tags_svg}

  <!-- RIGHT COLUMN: Floating Maker Collage -->
  <!-- Subtle Orbital Studio Guide -->
  <circle cx="728" cy="148" r="102" fill="none" stroke="#E0D5CA" stroke-width="1.2" stroke-dasharray="4 6" />
  <circle cx="622" cy="198" r="3" fill="{MARIGOLD}" opacity="0.8" />
  <circle cx="848" cy="84" r="3.5" fill="{MINT}" opacity="0.7" />
  <circle cx="826" cy="236" r="2.8" fill="{VIOLET}" opacity="0.65" />

  <!-- Artifact 1: Tilted Polaroid Photo Card (Pixloo nod) -->
  <g class="fl-a">
    <g transform="translate(658, 174) rotate(-8)" filter="url(#artifact-shadow)">
      <rect x="-56" y="-70" width="112" height="138" rx="16" fill="{WHITE}" stroke="{BORDER_WARM}" stroke-width="1.2" />
      <rect x="-46" y="-60" width="92" height="90" rx="11" fill="url(#polaroid-print)" />
      <circle cx="20" cy="-32" r="13" fill="#FFF2E0" opacity="0.90" />
      <path d="M-46 6 Q-14 -18 16 2 T46 -4 L46 19 Q46 30 35 30 L-35 30 Q-46 30 -46 19 Z" fill="#8C2A1A" opacity="0.48" />
      <!-- Subtle print meta bar -->
      <rect x="-44" y="42" width="44" height="6.5" rx="3.2" fill="#E8DFD5" />
      <circle cx="38" cy="45" r="4.5" fill="{CORAL}" opacity="0.85" />
    </g>
  </g>

  <!-- Artifact 2: Isometric 3D Pastel Cube/Tile (Three.js / Kalai nod) -->
  <g class="fl-b">
    <g transform="translate(792, 146)" filter="url(#artifact-shadow)">
      <!-- Solid pastel isometric faces -->
      <polygon points="0,-42 40,-20 0,2 -40,-20" fill="#E0EDFF" stroke="{COBALT}" stroke-width="1.3" stroke-linejoin="round" />
      <polygon points="-40,-20 0,2 0,42 -40,20" fill="#C7DCFE" stroke="{COBALT}" stroke-width="1.3" stroke-linejoin="round" />
      <polygon points="40,-20 0,2 0,42 40,20" fill="#A8F0DC" stroke="{MINT}" stroke-width="1.3" stroke-linejoin="round" />
      <!-- Subtle inner wireframe diamond -->
      <polygon points="0,-29 21,-17 0,-5 -21,-17" fill="none" stroke="{WHITE}" stroke-width="1.2" opacity="0.9" />
      <!-- Floating pixel dust dots -->
      <rect x="28" y="-44" width="6" height="6" rx="1.5" fill="{MARIGOLD}" opacity="0.92" />
      <rect x="44" y="-30" width="5" height="5" rx="1.2" fill="{CORAL}" opacity="0.85" />
      <rect x="46" y="-8" width="4" height="4" rx="1" fill="{COBALT}" opacity="0.78" />
    </g>
  </g>

  <!-- Artifact 3: Vibe Coding Prompt Bubble -->
  <g class="fl-c">
    <g transform="translate(626, 40)" filter="url(#bubble-shadow)">
      <rect x="0" y="0" width="178" height="39" rx="19.5" fill="{WHITE}" stroke="{BORDER_WARM}" stroke-width="1.2" />
      <path d="M26 38 L22 46 L35 38 Z" fill="{WHITE}" stroke="{BORDER_WARM}" stroke-width="1.2" stroke-linejoin="round" />
      <rect x="24" y="36" width="13" height="3" fill="{WHITE}" />
      <circle cx="20" cy="19.5" r="7" fill="{CORAL_SOFT}" />
      <text x="20" y="23" text-anchor="middle" font-family="{SANS}" font-size="9" font-weight="700" fill="{CORAL}">&#x2726;</text>
      <text x="34" y="23.5" font-family="{MONO}" font-size="11" font-weight="600" fill="{INK}">make it feel alive<tspan class="caret" fill="{CORAL}">|</tspan></text>
    </g>
  </g>

  <!-- Artifact 4: Sleek Cursor Arrow + Pulsing Coral Halo -->
  <g class="fl-d">
    <g transform="translate(736, 206)">
      <circle class="cursor-ring" cx="2" cy="2" r="10" fill="none" stroke="{CORAL}" stroke-width="1.8" />
      <path d="M2 2 L6 24 L11.5 16.5 L20 15.5 Z" fill="{INK}" stroke="{WHITE}" stroke-width="2" stroke-linejoin="round" />
    </g>
  </g>
</svg>
"""


def render_vibe_workflow() -> str:
    steps = [
        (
            28,
            "01 · SPARK",
            "#FEF6E4",
            "#F3DFB4",
            AMBER_DEEP,
            "Sketch, mood or wild ref",
            '<path d="M12 4 Q13.2 9.2 18.5 10.5 Q13.2 11.8 12 17 Q10.8 11.8 5.5 10.5 Q10.8 9.2 12 4 Z" fill="#D97706" />',
        ),
        (
            252,
            "02 · VIBE CODE",
            "#FFF0EB",
            "#F9D3C7",
            "#E85D3F",
            "AI-assisted rapid iteration",
            '<path d="M13.5 3.5 L6.5 11.8 H11.5 L10.2 18.5 L17.5 9.8 H12.5 Z" fill="#E85D3F" stroke="#E85D3F" stroke-width="0.6" stroke-linejoin="round" />',
        ),
        (
            476,
            "03 · CRAFT",
            "#EEF6FF",
            "#CCE0FD",
            COBALT,
            "Shaders, physics & micro-UI",
            '<polygon points="12,3.5 19.5,11 12,18.5 4.5,11" fill="#DCEBFF" stroke="#2563EB" stroke-width="1.6" stroke-linejoin="round" /><circle cx="12" cy="11" r="2.2" fill="#2563EB" />',
        ),
        (
            700,
            "04 · SHIP",
            "#ECFDF5",
            "#BCEFD6",
            "#059669",
            "Real Kotlin, React & Java",
            '<rect x="5" y="4.5" width="14" height="13" rx="3.2" fill="#D1FAE5" stroke="#059669" stroke-width="1.6" /><polyline points="8.5,11.2 11,13.6 15.6,8.6" fill="none" stroke="#059669" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" />',
        ),
    ]

    cards_svg = []
    for x, title, bg, stroke, accent, sub, icon in steps:
        cards_svg.append(
            f'  <rect x="{x}" y="48" width="192" height="82" rx="16" fill="{bg}" stroke="{stroke}" stroke-width="1.2" />\n'
            f'  <g transform="translate({x + 14}, {62})">\n'
            f'    <rect x="0" y="0" width="24" height="22" rx="7" fill="{WHITE}" opacity="0.88" />\n'
            f'    {icon}\n'
            f'  </g>\n'
            f'  <text x="{x + 46}" y="77" font-family="{MONO}" font-size="11" font-weight="700" letter-spacing="0.5" fill="{accent}">{escape(title)}</text>\n'
            f'  <text x="{x + 16}" y="108" font-family="{SANS}" font-size="12.2" font-weight="600" fill="{INK}">{escape(sub)}</text>'
        )

    connectors = []
    for cx in (220, 444, 668):
        connectors.append(
            f'  <path class="march" d="M{cx + 2} 89 Q{cx + 16} 79 {cx + 29} 89" fill="none" stroke="#C9BEB3" stroke-width="1.6" stroke-dasharray="4 3.5" stroke-linecap="round" />\n'
            f'  <polyline points="{cx + 25},84 {cx + 30},89 {cx + 25},93" fill="none" stroke="#B7ABA0" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round" />'
        )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="920" height="155" viewBox="0 0 920 155" role="img" aria-label="How I Build — The Vibe Coding Loop">
  <defs>
    <style>
      @keyframes dashFlow {{
        from {{ stroke-dashoffset: 15; }}
        to {{ stroke-dashoffset: 0; }}
      }}
      .march {{
        animation: dashFlow 1.8s linear infinite;
      }}
    </style>
  </defs>

  <rect x="0.75" y="0.75" width="918.5" height="153.5" rx="20" fill="{WHITE}" stroke="{BORDER}" stroke-width="1.5" />

  <circle cx="32" cy="26.5" r="3.5" fill="{CORAL}" />
  <text x="43" y="30" font-family="{MONO}" font-size="10.2" font-weight="700" letter-spacing="1.4" fill="{SUBTLE}">HOW I BUILD  &#x2014;  PROMPT TO SHIPPED PRODUCT</text>

{chr(10).join(connectors)}
{chr(10).join(cards_svg)}
</svg>
"""


def pills_row(pills: list[str], x_start: int, y: int, accent: str) -> str:
    nodes = []
    cur_x = x_start
    for pill in pills:
        w = max(54, int(len(pill) * 6.0 + 20))
        nodes.append(
            f'  <rect x="{cur_x}" y="{y}" width="{w}" height="24" rx="12" fill="{WHITE}" stroke="#E5DCD3" stroke-width="1" />\n'
            f'  <text x="{cur_x + w / 2.0:.1f}" y="{y + 15.5}" text-anchor="middle" font-family="{MONO}" font-size="9.8" font-weight="600" fill="{INK}">{escape(pill)}</text>'
        )
        cur_x += w + 7
    return "\n".join(nodes)


def render_bento_pixloo() -> str:
    pills = pills_row(["Kotlin", "Compose", "AGSL"], 26, 160, "#E86A4A")
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="448" height="210" viewBox="0 0 448 210" role="img" aria-label="Pixloo — Mobile Studio">
  <defs>
    <linearGradient id="px-print" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#FFA585" />
      <stop offset="100%" stop-color="#E65C3B" />
    </linearGradient>
    <filter id="px-sh" x="-20%" y="-20%" width="140%" height="150%">
      <feDropShadow dx="0" dy="8" stdDeviation="8" flood-color="#E86A4A" flood-opacity="0.16" />
    </filter>
    <style>
      @keyframes pxRipple {{
        0% {{ transform: scale(0.7); opacity: 0.78; }}
        100% {{ transform: scale(1.45); opacity: 0; }}
      }}
      .px-ring {{
        transform-box: fill-box;
        transform-origin: center;
        animation: pxRipple 2.8s ease-out infinite;
      }}
      .px-ring-delay {{
        transform-box: fill-box;
        transform-origin: center;
        animation: pxRipple 2.8s ease-out 1.4s infinite;
      }}
    </style>
  </defs>

  <rect x="0.75" y="0.75" width="446.5" height="208.5" rx="22" fill="#FFF5F0" stroke="#F4DDD2" stroke-width="1.5" />

  <text x="26" y="34" font-family="{MONO}" font-size="10" font-weight="700" letter-spacing="1.4" fill="#E86A4A">MOBILE STUDIO</text>
  <text x="26" y="66" font-family="{SANS}" font-size="26" font-weight="800" letter-spacing="-0.6" fill="{INK}">Pixloo</text>
  <text x="26" y="94" font-family="{SANS}" font-size="12.4" fill="{MUTED}">Live wallpaper studio with 6</text>
  <text x="26" y="112" font-family="{SANS}" font-size="12.4" fill="{MUTED}">GPU/AGSL shaders, Vernier dial</text>
  <text x="26" y="130" font-family="{SANS}" font-size="12.4" fill="{MUTED}">controls &amp; 60 FPS Lottie intro.</text>
{pills}

  <!-- Right Illustration: Mini Phone + Coral Polaroid + Liquid Ripples -->
  <g transform="translate(316, 22)" filter="url(#px-sh)">
    <rect x="0" y="0" width="96" height="168" rx="22" fill="{WHITE}" stroke="#EED8CE" stroke-width="1.5" />
    <rect x="6" y="6" width="84" height="156" rx="17" fill="#FAF3EE" />
    <!-- Top speaker pill -->
    <rect x="34" y="13" width="28" height="3.5" rx="1.75" fill="#DFCEC5" />
    <!-- Printed Polaroid Frame -->
    <rect x="16" y="42" width="64" height="76" rx="9" fill="{WHITE}" stroke="#EFE0D8" stroke-width="1" />
    <rect x="21" y="47" width="54" height="54" rx="6" fill="url(#px-print)" />
    <circle cx="59" cy="64" r="8" fill="#FFF3E5" opacity="0.88" />
    <path d="M21 86 Q36 73 50 83 T75 80 L75 95 Q75 101 69 101 L27 101 Q21 101 21 95 Z" fill="#9E331F" opacity="0.46" />
    <!-- Liquid-Glass Ripple Rings -->
    <circle class="px-ring" cx="48" cy="74" r="14" fill="none" stroke="{WHITE}" stroke-width="1.4" />
    <circle class="px-ring-delay" cx="48" cy="74" r="14" fill="none" stroke="{WHITE}" stroke-width="1.1" />
    <circle cx="48" cy="74" r="3" fill="{WHITE}" opacity="0.95" />
    <!-- Subtle home bar & bottom dots -->
    <rect x="28" y="135" width="40" height="4" rx="2" fill="#EBDAD1" />
    <rect x="34" y="152" width="28" height="2.6" rx="1.3" fill="#C7B6AC" />
  </g>
</svg>
"""


def render_bento_kalai() -> str:
    pills = pills_row(["Three.js", "WebGL", "GSAP"], 26, 160, "#B45309")
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="448" height="210" viewBox="0 0 448 210" role="img" aria-label="Kalai Tiles — 3D WebGL Showroom">
  <defs>
    <linearGradient id="kl-marble" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#FFFFFF" />
      <stop offset="55%" stop-color="#F6EFE1" />
      <stop offset="100%" stop-color="#E7D8BE" />
    </linearGradient>
    <filter id="kl-sh" x="-20%" y="-20%" width="140%" height="150%">
      <feDropShadow dx="0" dy="10" stdDeviation="9" flood-color="#785A28" flood-opacity="0.14" />
    </filter>
    <style>
      @keyframes klFloat {{
        0%, 100% {{ transform: translateY(0px); }}
        50% {{ transform: translateY(-5px); }}
      }}
      @keyframes klDust {{
        0%, 100% {{ transform: translate(0px, 0px); opacity: 0.85; }}
        50% {{ transform: translate(5px, -7px); opacity: 0.35; }}
      }}
      .kl-slab {{ animation: klFloat 4.8s ease-in-out infinite; }}
      .kl-p1 {{ animation: klDust 3.4s ease-in-out infinite; }}
      .kl-p2 {{ animation: klDust 4.1s ease-in-out 0.6s infinite; }}
    </style>
  </defs>

  <rect x="0.75" y="0.75" width="446.5" height="208.5" rx="22" fill="#F8F4EC" stroke="#EAE0CE" stroke-width="1.5" />

  <text x="26" y="34" font-family="{MONO}" font-size="10" font-weight="700" letter-spacing="1.4" fill="#B45309">3D WEBGL SHOWROOM</text>
  <text x="26" y="66" font-family="{SANS}" font-size="26" font-weight="800" letter-spacing="-0.6" fill="{INK}">Kalai Tiles</text>
  <text x="26" y="94" font-family="{SANS}" font-size="12.4" fill="{MUTED}">Interactive luxury showroom</text>
  <text x="26" y="112" font-family="{SANS}" font-size="12.4" fill="{MUTED}">with particle-dissolve 3D marble</text>
  <text x="26" y="130" font-family="{SANS}" font-size="12.4" fill="{MUTED}">slabs &amp; mouse-reactive gradients.</text>
{pills}

  <!-- Right Illustration: Floating Tilted 3D Marble Slab + Golden Dust -->
  <ellipse cx="362" cy="172" rx="46" ry="9" fill="#B45309" opacity="0.12" />
  <g class="kl-slab">
    <g transform="translate(362, 106)" filter="url(#kl-sh)">
      <!-- Side bevel thickness -->
      <polygon points="-46,-28 8,-52 52,-18 52,-8 -2,26 -46,-18" fill="#D2BF9C" />
      <polygon points="-46,-28 -2,16 -2,26 -46,-18" fill="#C2AB83" />
      <polygon points="-2,16 52,-18 52,-8 -2,26" fill="#E3D2B4" />
      <!-- Top polished marble face -->
      <polygon points="-46,-28 8,-52 52,-18 -2,16" fill="url(#kl-marble)" stroke="#FFFFFF" stroke-width="1.2" stroke-linejoin="round" />
      <!-- Delicate golden veins across marble -->
      <path d="M-26 -24 Q-4 -32 14 -14 T36 -20" fill="none" stroke="#D49A3A" stroke-width="1.4" opacity="0.65" stroke-linecap="round" />
      <path d="M-12 -39 Q4 -26 -4 -8" fill="none" stroke="#C98A2E" stroke-width="1.0" opacity="0.45" stroke-linecap="round" />
      <!-- Dissolve pixels peeling off upper-right corner -->
      <g class="kl-p1">
        <rect x="40" y="-36" width="7" height="7" rx="1.2" fill="#EAB308" opacity="0.88" />
        <rect x="52" y="-44" width="5" height="5" rx="1" fill="#D97706" opacity="0.72" />
        <rect x="48" y="-26" width="4" height="4" rx="1" fill="#FDE047" opacity="0.90" />
      </g>
      <g class="kl-p2">
        <rect x="30" y="-50" width="5" height="5" rx="1" fill="#EAB308" opacity="0.70" />
        <rect x="58" y="-34" width="3.5" height="3.5" rx="0.8" fill="#B45309" opacity="0.58" />
        <circle cx="44" cy="-54" r="2.2" fill="#F59E0B" opacity="0.65" />
      </g>
    </g>
  </g>
</svg>
"""


def render_bento_packture() -> str:
    pills = pills_row(["React", "3D Models", "UI/UX"], 26, 160, COBALT)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="448" height="210" viewBox="0 0 448 210" role="img" aria-label="Packture — Interactive 3D Web">
  <defs>
    <filter id="pk-sh" x="-20%" y="-20%" width="140%" height="150%">
      <feDropShadow dx="0" dy="9" stdDeviation="9" flood-color="#2563EB" flood-opacity="0.14" />
    </filter>
    <style>
      @keyframes pkFloat {{
        0%, 100% {{ transform: translateY(0px); }}
        50% {{ transform: translateY(-4.5px); }}
      }}
      .pk-box {{ animation: pkFloat 4.6s ease-in-out infinite; }}
    </style>
  </defs>

  <rect x="0.75" y="0.75" width="446.5" height="208.5" rx="22" fill="#F0F6FF" stroke="#D3E3FC" stroke-width="1.5" />

  <text x="26" y="34" font-family="{MONO}" font-size="10" font-weight="700" letter-spacing="1.4" fill="{COBALT}">INTERACTIVE 3D WEB</text>
  <text x="26" y="66" font-family="{SANS}" font-size="26" font-weight="800" letter-spacing="-0.6" fill="{INK}">Packture</text>
  <text x="26" y="94" font-family="{SANS}" font-size="12.4" fill="{MUTED}">Responsive 3D product catalog</text>
  <text x="26" y="112" font-family="{SANS}" font-size="12.4" fill="{MUTED}">with dynamic variants, smart</text>
  <text x="26" y="130" font-family="{SANS}" font-size="12.4" fill="{MUTED}">filtering &amp; live color switching.</text>
{pills}

  <!-- Right Illustration: Isometric 3D Packaging Box + 3 Color Swatch Dots -->
  <ellipse cx="364" cy="152" rx="40" ry="7.5" fill="{COBALT}" opacity="0.10" />
  <g class="pk-box">
    <g transform="translate(364, 96)" filter="url(#pk-sh)">
      <!-- Top face -->
      <polygon points="0,-42 46,-18 0,6 -46,-18" fill="#FFFFFF" stroke="{COBALT}" stroke-width="1.4" stroke-linejoin="round" />
      <!-- Sealing tape strip across top -->
      <polygon points="-24,-30 22,-6 12,-1 -34,-25" fill="#DBEAFE" opacity="0.92" />
      <!-- Left face -->
      <polygon points="-46,-18 0,6 0,52 -46,28" fill="#DCEAFF" stroke="{COBALT}" stroke-width="1.4" stroke-linejoin="round" />
      <!-- Right face -->
      <polygon points="46,-18 0,6 0,52 46,28" fill="#BFDBFE" stroke="{COBALT}" stroke-width="1.4" stroke-linejoin="round" />
      <!-- Minimal printed label accent on left face -->
      <polygon points="-34,-1 -12,11 -12,24 -34,12" fill="#FFFFFF" opacity="0.82" />
      <line x1="-29" y1="8" x2="-17" y2="14.5" stroke="{COBALT}" stroke-width="1.8" stroke-linecap="round" />
    </g>
  </g>

  <!-- Floating Interactive Color-Swatch Selector Pill -->
  <rect x="328" y="162" width="72" height="24" rx="12" fill="{WHITE}" stroke="#D3E3FC" stroke-width="1" />
  <circle cx="345" cy="174" r="6" fill="none" stroke="{COBALT}" stroke-width="1.4" />
  <circle cx="345" cy="174" r="3.6" fill="{COBALT}" />
  <circle cx="364" cy="174" r="4.2" fill="{CORAL}" />
  <circle cx="383" cy="174" r="4.2" fill="{MINT}" />
</svg>
"""


def render_bento_lab() -> str:
    pills = pills_row(["Vibe Coding", "Spring Boot", "3D Motion"], 26, 160, MINT)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="448" height="210" viewBox="0 0 448 210" role="img" aria-label="Motion, Shaders &amp; APIs">
  <defs>
    <linearGradient id="lb-glass" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0.92" />
      <stop offset="50%" stop-color="#D7F5EE" stop-opacity="0.72" />
      <stop offset="100%" stop-color="#A7EBD9" stop-opacity="0.65" />
    </linearGradient>
    <clipPath id="lb-pill-clip">
      <rect x="316" y="88" width="96" height="36" rx="18" />
    </clipPath>
    <filter id="lb-sh" x="-20%" y="-25%" width="140%" height="160%">
      <feDropShadow dx="0" dy="9" stdDeviation="9" flood-color="#0D9488" flood-opacity="0.16" />
    </filter>
    <style>
      @keyframes lbSheen {{
        0% {{ transform: translateX(-80px) skewX(-22deg); }}
        100% {{ transform: translateX(130px) skewX(-22deg); }}
      }}
      .lb-glint {{ animation: lbSheen 3.8s ease-in-out infinite; }}
    </style>
  </defs>

  <rect x="0.75" y="0.75" width="446.5" height="208.5" rx="22" fill="#EFFAF6" stroke="#CBECE0" stroke-width="1.5" />

  <text x="26" y="34" font-family="{MONO}" font-size="10" font-weight="700" letter-spacing="1.4" fill="{MINT}">PLAYGROUND &amp; BACKEND</text>
  <text x="26" y="65" font-family="{SANS}" font-size="21.5" font-weight="800" letter-spacing="-0.5" fill="{INK}">Motion, Shaders &amp; APIs</text>
  <text x="26" y="94" font-family="{SANS}" font-size="12.4" fill="{MUTED}">WebGL liquid-glass buttons, 3D</text>
  <text x="26" y="112" font-family="{SANS}" font-size="12.4" fill="{MUTED}">brand intros, calligraphy reveals</text>
  <text x="26" y="130" font-family="{SANS}" font-size="12.4" fill="{MUTED}">&amp; Spring Boot REST engines.</text>
{pills}

  <!-- Right Illustration: Liquid-Glass Pill Button + Diagonal Sheen + Orbital Ring -->
  <g transform="translate(364, 106)">
    <ellipse rx="62" ry="26" transform="rotate(-24)" fill="none" stroke="{MINT}" stroke-width="1.3" stroke-dasharray="5 5" opacity="0.58" />
    <circle cx="48" cy="-34" r="4" fill="{CORAL}" opacity="0.85" />
    <circle cx="-46" cy="30" r="3.5" fill="{COBALT}" opacity="0.72" />
    <path d="M-38 -36 Q-36 -29 -29 -27 Q-36 -25 -38 -18 Q-40 -25 -47 -27 Q-40 -29 -38 -36 Z" fill="{MINT}" opacity="0.85" />
  </g>
  <g filter="url(#lb-sh)">
    <rect x="316" y="88" width="96" height="36" rx="18" fill="url(#lb-glass)" stroke="{WHITE}" stroke-width="1.8" />
    <rect x="316" y="88" width="96" height="36" rx="18" fill="none" stroke="{MINT}" stroke-opacity="0.35" stroke-width="1" />
  </g>
  <g clip-path="url(#lb-pill-clip)">
    <rect class="lb-glint" x="316" y="84" width="22" height="44" fill="{WHITE}" opacity="0.72" />
  </g>
  <text x="364" y="110" text-anchor="middle" font-family="{SANS}" font-size="12" font-weight="700" fill="#0F5149">Glass  &#x2726;</text>
</svg>
"""


def render_creative_stack() -> str:
    rows = [
        ("Vibe & AI", CORAL, ["Vibe Coding", "Antigravity", "AI Prototyping", "Rapid UI Iteration"]),
        ("3D & Motion", COBALT, ["Three.js", "WebGL Shaders", "AGSL", "GSAP", "Lottie", "3D Motion Graphics"]),
        ("Web & Mobile", MINT, ["Kotlin", "Jetpack Compose", "React", "JavaScript", "HTML / CSS"]),
        ("Backend & Core", AMBER_DEEP, ["Java", "Spring Boot", "Hibernate / JPA", "REST APIs", "MySQL", "Python"]),
    ]

    markup = []
    for r_idx, (label, dot_color, items) in enumerate(rows):
        ry = 48 + r_idx * 39
        markup.append(
            f'  <text x="28" y="{ry + 18}" font-family="{MONO}" font-size="10.8" font-weight="700" letter-spacing="0.4" fill="{MUTED}">{escape(label)}</text>'
        )
        px = 166
        for item in items:
            w = max(62, int(len(item) * 6.45 + 34))
            markup.append(
                f'  <rect x="{px}" y="{ry + 2}" width="{w}" height="28" rx="14" fill="#EBE2D7" opacity="0.78" />\n'
                f'  <rect x="{px}" y="{ry}" width="{w}" height="28" rx="14" fill="{WHITE}" stroke="#E6DCD1" stroke-width="1" />\n'
                f'  <circle cx="{px + 14}" cy="{ry + 14}" r="3.4" fill="{dot_color}" />\n'
                f'  <text x="{px + 24}" y="{ry + 18}" font-family="{SANS}" font-size="11.6" font-weight="600" fill="{INK}">{escape(item)}</text>'
            )
            px += w + 10

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="920" height="215" viewBox="0 0 920 215" role="img" aria-label="Toolbox and Playground Sticker Board">
  <rect x="0.75" y="0.75" width="918.5" height="213.5" rx="22" fill="{PORCELAIN}" stroke="{BORDER_WARM}" stroke-width="1.5" />

  <circle cx="32" cy="26.5" r="3.5" fill="{COBALT}" />
  <text x="43" y="30" font-family="{MONO}" font-size="10.2" font-weight="700" letter-spacing="1.4" fill="{SUBTLE}">TOOLBOX &amp; PLAYGROUND</text>

{chr(10).join(markup)}
</svg>
"""


def render_studio_footer() -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="920" height="105" viewBox="0 0 920 105" role="img" aria-label="Studio Sign-Off">
  <rect x="0.75" y="0.75" width="918.5" height="103.5" rx="20" fill="{WHITE}" stroke="{BORDER}" stroke-width="1.5" />

  <!-- Subtle Pastel Geometric Confetti (Edges Only) -->
  <circle cx="52" cy="34" r="6" fill="{CORAL}" opacity="0.28" />
  <polygon points="90,62 98,76 82,76" fill="{COBALT}" opacity="0.22" />
  <path d="M126 24 Q127.6 30 133.5 31.5 Q127.6 33 126 39 Q124.4 33 118.5 31.5 Q124.4 30 126 24 Z" fill="{MARIGOLD}" opacity="0.65" />
  <rect x="40" y="72" width="12" height="5" rx="2.5" transform="rotate(-22 46 74)" fill="{MINT}" opacity="0.45" />

  <polygon points="866,24 873,31 866,38 859,31" fill="{MINT}" opacity="0.38" />
  <circle cx="826" cy="70" r="5" fill="{VIOLET}" opacity="0.24" />
  <path d="M792 26 Q793.5 31.5 799 33 Q793.5 34.5 792 40 Q790.5 34.5 785 33 Q790.5 31.5 792 26 Z" fill="{CORAL}" opacity="0.52" />
  <polygon points="880,68 889,78 874,80" fill="{MARIGOLD}" opacity="0.48" />

  <text x="460" y="49" text-anchor="middle" font-family="{SANS}" font-size="16.5" font-weight="700" letter-spacing="-0.2" fill="{INK}">Always down to vibe-code wild prototypes &amp; ship polished products.</text>
  <text x="460" y="74" text-anchor="middle" font-family="{MONO}" font-size="11.5" font-weight="600" letter-spacing="0.6" fill="{SUBTLE}">Crafted in Tamil Nadu  &#x2022;  @Ganesh-17l</text>
</svg>
"""


def write_and_validate(path: Path, svg: str) -> None:
    try:
        ET.fromstring(svg)
    except ET.ParseError as exc:
        raise RuntimeError(f"XML parse error in {path.name}: {exc}") from exc
    path.write_text(svg, encoding="utf-8")
    print(f"Validated & wrote {path.name} ({len(svg)} bytes)")


def main() -> None:
    repo_root = Path(__file__).resolve().parent.parent
    assets = repo_root / "assets"
    assets.mkdir(parents=True, exist_ok=True)

    outputs = {
        "studio-hero.svg": render_studio_hero(),
        "vibe-workflow.svg": render_vibe_workflow(),
        "bento-pixloo.svg": render_bento_pixloo(),
        "bento-kalai.svg": render_bento_kalai(),
        "bento-packture.svg": render_bento_packture(),
        "bento-lab.svg": render_bento_lab(),
        "creative-stack.svg": render_creative_stack(),
        "studio-footer.svg": render_studio_footer(),
    }
    for name, svg in outputs.items():
        write_and_validate(assets / name, svg)


if __name__ == "__main__":
    main()
