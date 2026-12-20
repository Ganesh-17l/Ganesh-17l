#!/usr/bin/env python3
"""
Build the flagship 1:1 light-mode editorial SVG suite for Ganesh-17l's GitHub Profile.

Design system:
- Full-width assets: 840px wide (exact GitHub README column width — zero downscaling blur)
- Half-width project cards: 412px wide (pair at 49% side-by-side without HTML table borders)
- Primary identity: Java Full-Stack Developer (Cobalt #2563EB, Terracotta #EA580C, Slate #0F172A)
- Separate chapter: The Vibe Coding & Creative Lab (Iris #6366F1, Coral #F05A3E, Mint #0D9488)
"""

from __future__ import annotations

from pathlib import Path
from xml.sax.saxutils import escape
import xml.etree.ElementTree as ET

# Palette
WHITE = "#FFFFFF"
ALABASTER = "#FAFAF8"
BORDER = "#E4E4E7"
BORDER_SUBTLE = "#ECEEF2"
INK = "#09090B"
HEADING = "#18181B"
BODY = "#3F3F46"
MUTED = "#52525B"
META = "#71717A"

COBALT = "#2563EB"
COBALT_SOFT = "#EFF6FF"
TERRACOTTA = "#EA580C"
TERRACOTTA_SOFT = "#FFF7ED"
INDIGO = "#4F46E5"
INDIGO_SOFT = "#EEF2FF"
IRIS = "#6366F1"
VIOLET = "#7C3AED"
VIOLET_DEEP = "#6D28D9"
CORAL = "#F05A3E"
MINT = "#0D9488"
MINT_SOFT = "#F0FDFA"
EMERALD = "#10B981"
AMBER = "#B45309"
AMBER_SOFT = "#FFFBEB"

SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', 'Inter', Helvetica, Arial, sans-serif"
MONO = "'JetBrains Mono', 'SFMono-Regular', Consolas, monospace"


def render_hero_banner() -> str:
    # Bottom pills (left column)
    pills = [
        ("Java & Spring Boot", COBALT),
        ("React & MySQL", TERRACOTTA),
        ("3D · GPU · Vibe Lab", IRIS),
    ]
    pill_nodes = []
    px = 44
    for label, dot in pills:
        w = int(len(label) * 7.2 + 34)
        pill_nodes.append(
            f'  <rect x="{px}" y="226" width="{w}" height="32" rx="16" fill="#F8FAFC" stroke="#E2E8F0" stroke-width="1" />\n'
            f'  <circle cx="{px + 14}" cy="242" r="3.5" fill="{dot}" />\n'
            f'  <text x="{px + 25}" y="246.5" font-family="{SANS}" font-size="13" font-weight="600" fill="{HEADING}">{escape(label)}</text>'
        )
        px += w + 10
    pills_svg = "\n".join(pill_nodes)

    # Architectural 28px drafting grid lines
    grid_lines = []
    for gx in range(28, 840, 28):
        grid_lines.append(f'    <line x1="{gx}" y1="0" x2="{gx}" y2="290" />')
    for gy in range(28, 290, 28):
        grid_lines.append(f'    <line x1="0" y1="{gy}" x2="840" y2="{gy}" />')
    grid_svg = "\n".join(grid_lines)

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="840" height="290" viewBox="0 0 840 290" role="img" aria-label="Ganesh M — Java Full-Stack Developer">
  <defs>
    <clipPath id="hero-clip">
      <rect x="0.5" y="0.5" width="839" height="289" rx="20" />
    </clipPath>
    <radialGradient id="hero-cobalt-wash" cx="0.86" cy="0.16" r="0.52">
      <stop offset="0%" stop-color="{COBALT}" stop-opacity="0.14" />
      <stop offset="100%" stop-color="{WHITE}" stop-opacity="0" />
    </radialGradient>
    <radialGradient id="hero-amber-wash" cx="0.82" cy="0.90" r="0.46">
      <stop offset="0%" stop-color="{TERRACOTTA}" stop-opacity="0.12" />
      <stop offset="100%" stop-color="{WHITE}" stop-opacity="0" />
    </radialGradient>
    <linearGradient id="hero-top-accent" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{COBALT}" />
      <stop offset="50%" stop-color="{TERRACOTTA}" />
      <stop offset="100%" stop-color="{MINT}" stop-opacity="0.2" />
    </linearGradient>
    <filter id="tier-shadow" x="-15%" y="-20%" width="130%" height="160%">
      <feDropShadow dx="0" dy="8" stdDeviation="10" flood-color="#0F172A" flood-opacity="0.06" />
    </filter>
    <style>
      @keyframes statusPulse {{
        0% {{ transform: scale(1); opacity: 0.72; }}
        70% {{ transform: scale(2.2); opacity: 0; }}
        100% {{ transform: scale(2.2); opacity: 0; }}
      }}
      @keyframes tierFloatTop {{
        0%, 100% {{ transform: translateY(0px); }}
        50% {{ transform: translateY(-3px); }}
      }}
      @keyframes tierFloatMid {{
        0%, 100% {{ transform: translateY(0px); }}
        50% {{ transform: translateY(-1.8px); }}
      }}
      @keyframes signalDown {{
        from {{ stroke-dashoffset: 24; }}
        to {{ stroke-dashoffset: 0; }}
      }}
      .pulse-dot {{
        transform-box: fill-box;
        transform-origin: center;
        animation: statusPulse 2.4s cubic-bezier(0.22, 1, 0.36, 1) infinite;
      }}
      .tier-top {{ animation: tierFloatTop 5.2s ease-in-out infinite; }}
      .tier-mid {{ animation: tierFloatMid 5.2s ease-in-out 0.35s infinite; }}
      .signal-rail {{ animation: signalDown 1.7s linear infinite; }}
    </style>
  </defs>

  <g clip-path="url(#hero-clip)">
    <rect x="0" y="0" width="840" height="290" fill="{WHITE}" />
    <g stroke="#F1F5F9" stroke-width="1">
{grid_svg}
    </g>
    <rect x="0" y="0" width="840" height="290" fill="url(#hero-cobalt-wash)" />
    <rect x="0" y="0" width="840" height="290" fill="url(#hero-amber-wash)" />
    <rect x="0" y="0" width="840" height="3" fill="url(#hero-top-accent)" />
  </g>
  <rect x="0.5" y="0.5" width="839" height="289" rx="20" fill="none" stroke="{BORDER}" stroke-width="1" />

  <!-- LEFT COLUMN: Primary Java Full-Stack Identity -->
  <circle class="pulse-dot" cx="50" cy="48" r="4" fill="{EMERALD}" />
  <circle cx="50" cy="48" r="4" fill="{EMERALD}" />
  <text x="64" y="52" font-family="{MONO}" font-size="11.5" font-weight="700" letter-spacing="1.0" fill="{COBALT}">JAVA FULL-STACK DEVELOPER  &#x00B7;  TAMIL NADU, INDIA</text>

  <text x="44" y="114" font-family="{SANS}" font-size="48" font-weight="800" letter-spacing="-1.5" fill="{INK}">Ganesh M</text>

  <text x="44" y="150" font-family="{SANS}" font-size="17" font-weight="600" fill="#27272A">Building scalable Spring Boot &amp; React applications</text>

  <text x="44" y="179" font-family="{SANS}" font-size="14.5" font-weight="400" fill="{MUTED}">Backed by clean Java architecture &#x2014; expanded by</text>
  <text x="44" y="200" font-family="{SANS}" font-size="14.5" font-weight="400" fill="{MUTED}">3D WebGL, Android GPU &amp; Vibe Coding.</text>

{pills_svg}

  <!-- RIGHT COLUMN: Animated 3-Tier Architectural Stack Diagram (x = 532..804) -->
  <!-- Fine Vertical Connector Rails behind tiers -->
  <line x1="600" y1="84" x2="600" y2="230" stroke="#CBD5E1" stroke-width="1.2" />
  <line x1="668" y1="84" x2="668" y2="230" stroke="#CBD5E1" stroke-width="1.2" />
  <line x1="736" y1="84" x2="736" y2="230" stroke="#CBD5E1" stroke-width="1.2" />

  <!-- Animated Signal Pulses gliding down between layers -->
  <line class="signal-rail" x1="600" y1="84" x2="600" y2="230" stroke="{COBALT}" stroke-width="2" stroke-dasharray="6 18" stroke-linecap="round" />
  <line class="signal-rail" x1="668" y1="84" x2="668" y2="230" stroke="{TERRACOTTA}" stroke-width="2" stroke-dasharray="6 18" stroke-linecap="round" style="animation-delay: -0.55s;" />
  <line class="signal-rail" x1="736" y1="84" x2="736" y2="230" stroke="{MINT}" stroke-width="2" stroke-dasharray="6 18" stroke-linecap="round" style="animation-delay: -1.1s;" />

  <!-- Bottom Tier: DATA & ENGINE (Mint #0D9488) -->
  <g transform="translate(534, 198)" filter="url(#tier-shadow)">
    <rect x="0" y="0" width="268" height="58" rx="13" fill="#F0FDFA" stroke="{MINT}" stroke-opacity="0.45" stroke-width="1.2" />
    <rect x="0" y="14" width="3.5" height="30" rx="1.75" fill="{MINT}" />
    <text x="18" y="25" font-family="{MONO}" font-size="11" font-weight="700" letter-spacing="0.9" fill="{MINT}">DATA &amp; ENGINE</text>
    <text x="18" y="45" font-family="{SANS}" font-size="13" font-weight="600" fill="{HEADING}">MySQL &#x00B7; GPU Shaders</text>
    <circle cx="248" cy="29" r="5" fill="{MINT}" fill-opacity="0.18" />
    <circle cx="248" cy="29" r="2.5" fill="{MINT}" />
  </g>

  <!-- Middle Tier: SPRING BOOT API (Terracotta #EA580C) -->
  <g class="tier-mid">
    <g transform="translate(534, 118)" filter="url(#tier-shadow)">
      <rect x="0" y="0" width="268" height="58" rx="13" fill="{WHITE}" stroke="{TERRACOTTA}" stroke-opacity="0.45" stroke-width="1.2" />
      <rect x="0" y="14" width="3.5" height="30" rx="1.75" fill="{TERRACOTTA}" />
      <text x="18" y="25" font-family="{MONO}" font-size="11" font-weight="700" letter-spacing="0.9" fill="{TERRACOTTA}">SPRING BOOT API</text>
      <text x="18" y="45" font-family="{SANS}" font-size="13" font-weight="600" fill="{HEADING}">REST &#x00B7; JPA &#x00B7; Hibernate</text>
      <circle cx="248" cy="29" r="5" fill="{TERRACOTTA}" fill-opacity="0.18" />
      <circle cx="248" cy="29" r="2.5" fill="{TERRACOTTA}" />
    </g>
  </g>

  <!-- Top Tier: UI / 3D / MOBILE (Cobalt #2563EB) -->
  <g class="tier-top">
    <g transform="translate(534, 38)" filter="url(#tier-shadow)">
      <rect x="0" y="0" width="268" height="58" rx="13" fill="{WHITE}" stroke="{COBALT}" stroke-opacity="0.48" stroke-width="1.2" />
      <rect x="0" y="14" width="3.5" height="30" rx="1.75" fill="{COBALT}" />
      <text x="18" y="25" font-family="{MONO}" font-size="11" font-weight="700" letter-spacing="0.9" fill="{COBALT}">UI / 3D / MOBILE</text>
      <text x="18" y="45" font-family="{SANS}" font-size="13" font-weight="600" fill="{HEADING}">React &#x00B7; Three.js &#x00B7; Compose</text>
      <circle cx="248" cy="29" r="5" fill="{COBALT}" fill-opacity="0.18" />
      <circle cx="248" cy="29" r="2.5" fill="{COBALT}" />
    </g>
  </g>

  <!-- Subtle Right Rail Connector Dots -->
  <circle cx="600" cy="96" r="2.4" fill="{COBALT}" />
  <circle cx="668" cy="176" r="2.4" fill="{TERRACOTTA}" />
  <circle cx="736" cy="198" r="2.4" fill="{MINT}" />
</svg>
"""


def render_fullstack_core() -> str:
    pillars = [
        (
            16,
            COBALT,
            "BACKEND & CORE JAVA",
            # Clean 24x24 geometric server-stack icon (1.8px stroke)
            f'<rect x="3" y="4" width="18" height="6" rx="1.5" fill="none" stroke="{COBALT}" stroke-width="1.8" />'
            f'<rect x="3" y="14" width="18" height="6" rx="1.5" fill="none" stroke="{COBALT}" stroke-width="1.8" />'
            f'<circle cx="7" cy="7" r="1" fill="{COBALT}" />'
            f'<circle cx="7" cy="17" r="1" fill="{COBALT}" />',
            [
                "Java & Core OOP",
                "Spring Boot",
                "Spring Framework",
                "RESTful Web Services",
                "Spring Data JPA",
                "Hibernate & JDBC",
            ],
        ),
        (
            291,
            TERRACOTTA,
            "FRONTEND & DATA",
            # Clean 24x24 geometric browser/layer icon
            f'<rect x="3" y="4" width="18" height="16" rx="2.5" fill="none" stroke="{TERRACOTTA}" stroke-width="1.8" />'
            f'<line x1="3" y1="9.5" x2="21" y2="9.5" stroke="{TERRACOTTA}" stroke-width="1.8" />'
            f'<circle cx="6.8" cy="6.8" r="0.9" fill="{TERRACOTTA}" />'
            f'<circle cx="9.8" cy="6.8" r="0.9" fill="{TERRACOTTA}" />'
            f'<path d="M8 14.2 H16" stroke="{TERRACOTTA}" stroke-width="1.8" stroke-linecap="round" />',
            [
                "React & Hooks",
                "JavaScript (ES6+)",
                "HTML5 & Modern CSS",
                "MySQL & SQL",
                "Python & Pandas",
                "Matplotlib & Seaborn",
            ],
        ),
        (
            566,
            "#0F172A",
            "WORKFLOW & QUALITY",
            # Clean 24x24 geometric branch/check icon
            f'<circle cx="7" cy="6.5" r="2.2" fill="none" stroke="#0F172A" stroke-width="1.8" />'
            f'<circle cx="7" cy="17.5" r="2.2" fill="none" stroke="#0F172A" stroke-width="1.8" />'
            f'<circle cx="17" cy="11.5" r="2.2" fill="none" stroke="#0F172A" stroke-width="1.8" />'
            f'<path d="M7 8.7 V15.3 M9.2 6.8 C13 6.8 14.5 9.2 14.8 11.2" fill="none" stroke="#0F172A" stroke-width="1.8" stroke-linecap="round" />',
            [
                "Git & GitHub",
                "Maven Build",
                "Postman API Testing",
                "JUnit / JVM Tests",
                "Clean Architecture",
                "Responsive UI/UX",
            ],
        ),
    ]

    cards = []
    for idx, (x, accent, title, icon, items) in enumerate(pillars):
        rows = []
        for i, item in enumerate(items):
            ry = 86 + i * 24
            rows.append(
                f'  <circle cx="{x + 24}" cy="{ry - 4.2}" r="2.8" fill="{accent}" opacity="0.82" />\n'
                f'  <text x="{x + 36}" y="{ry}" font-family="{SANS}" font-size="13.5" font-weight="500" fill="{HEADING}">{escape(item)}</text>'
            )
        cards.append(
            f'  <g filter="url(#core-shadow)">\n'
            f'    <rect x="{x}" y="14" width="258" height="222" rx="16" fill="{WHITE}" stroke="{BORDER}" stroke-width="1" />\n'
            f'    <g clip-path="url(#pillar-clip-{idx})">\n'
            f'      <rect x="{x}" y="14" width="258" height="3.5" fill="{accent}" />\n'
            f'    </g>\n'
            f'  </g>\n'
            f'  <g transform="translate({x + 20}, 30)">{icon}</g>\n'
            f'  <text x="{x + 52}" y="46.5" font-family="{MONO}" font-size="11.2" font-weight="700" letter-spacing="0.8" fill="{accent}">{escape(title)}</text>\n'
            f'  <line x1="{x + 20}" y1="64" x2="{x + 238}" y2="64" stroke="#F1F5F9" stroke-width="1" />\n'
            + "\n".join(rows)
        )

    clips = "\n".join(
        f'    <clipPath id="pillar-clip-{i}"><rect x="{p[0]}" y="14" width="258" height="222" rx="16" /></clipPath>'
        for i, p in enumerate(pillars)
    )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="840" height="250" viewBox="0 0 840 250" role="img" aria-label="Java Full-Stack Engineering Core">
  <defs>
{clips}
    <filter id="core-shadow" x="-8%" y="-8%" width="116%" height="124%">
      <feDropShadow dx="0" dy="6" stdDeviation="8" flood-color="#0F172A" flood-opacity="0.05" />
    </filter>
  </defs>

  <rect x="0.5" y="0.5" width="839" height="249" rx="20" fill="{ALABASTER}" stroke="{BORDER}" stroke-width="1" />
{chr(10).join(cards)}
</svg>
"""


def render_work_card(
    card_id: str,
    accent: str,
    soft_bg: str,
    eyebrow: str,
    title: str,
    line1: str,
    line2: str,
    schematic_svg: str,
    tags: list[str],
    show_arrow: bool = True,
) -> str:
    tag_line = "  ·  ".join(tags)
    arrow_svg = ""
    if show_arrow:
        arrow_svg = (
            f'  <g stroke="{META}" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" fill="none">\n'
            f'    <line x1="378" y1="34" x2="387" y2="25" />\n'
            f'    <polyline points="380,25 387,25 387,32" />\n'
            f'  </g>'
        )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="412" height="236" viewBox="0 0 412 236" role="img" aria-label="{escape(title)}">
  <defs>
    <clipPath id="wc-clip-{card_id}">
      <rect x="0.5" y="0.5" width="411" height="235" rx="18" />
    </clipPath>
    <filter id="wc-sh-{card_id}" x="-5%" y="-5%" width="110%" height="120%">
      <feDropShadow dx="0" dy="4" stdDeviation="6" flood-color="#0F172A" flood-opacity="0.04" />
    </filter>
    <style>
      @keyframes pulseFlow-{card_id} {{
        from {{ stroke-dashoffset: 16; }}
        to {{ stroke-dashoffset: 0; }}
      }}
      .flow-{card_id} {{ animation: pulseFlow-{card_id} 1.9s linear infinite; }}
    </style>
  </defs>

  <g clip-path="url(#wc-clip-{card_id})" filter="url(#wc-sh-{card_id})">
    <rect x="0" y="0" width="412" height="236" fill="{WHITE}" />
    <rect x="0" y="0" width="412" height="3.5" fill="{accent}" />
  </g>
  <rect x="0.5" y="0.5" width="411" height="235" rx="18" fill="none" stroke="{BORDER}" stroke-width="1" />

  <text x="24" y="34" font-family="{MONO}" font-size="11" font-weight="700" letter-spacing="0.9" fill="{accent}">{escape(eyebrow)}</text>
{arrow_svg}

  <text x="24" y="64" font-family="{SANS}" font-size="22" font-weight="700" letter-spacing="-0.5" fill="{INK}">{escape(title)}</text>

  <text x="24" y="92" font-family="{SANS}" font-size="13.8" font-weight="400" fill="{BODY}">{escape(line1)}</text>
  <text x="24" y="112" font-family="{SANS}" font-size="13.8" font-weight="400" fill="{BODY}">{escape(line2)}</text>

  <!-- Dedicated Architectural Schematic Band -->
  <rect x="24" y="132" width="364" height="54" rx="11" fill="{soft_bg}" stroke="{BORDER_SUBTLE}" stroke-width="1" />
{schematic_svg}

  <!-- Clean Mono Footer Tags -->
  <text x="24" y="213" font-family="{MONO}" font-size="12" font-weight="600" fill="{MUTED}">{escape(tag_line)}</text>
</svg>
"""


def build_work_cards() -> dict[str, str]:
    # 01 Spring Boot CRUD Platform
    spring_schem = f"""  <rect x="42" y="146" width="90" height="26" rx="7" fill="{WHITE}" stroke="{COBALT}" stroke-opacity="0.45" stroke-width="1" />
  <text x="87" y="163" text-anchor="middle" font-family="{MONO}" font-size="11" font-weight="700" fill="{COBALT}">POST /api</text>
  <line class="flow-spring" x1="132" y1="159" x2="162" y2="159" stroke="{COBALT}" stroke-width="1.6" stroke-dasharray="4 4" />
  <rect x="162" y="146" width="92" height="26" rx="7" fill="{WHITE}" stroke="#CBD5E1" stroke-width="1" />
  <text x="208" y="163" text-anchor="middle" font-family="{MONO}" font-size="11" font-weight="700" fill="{HEADING}">Service</text>
  <line class="flow-spring" x1="254" y1="159" x2="284" y2="159" stroke="{COBALT}" stroke-width="1.6" stroke-dasharray="4 4" />
  <rect x="284" y="146" width="84" height="26" rx="7" fill="{WHITE}" stroke="{MINT}" stroke-opacity="0.45" stroke-width="1" />
  <text x="326" y="163" text-anchor="middle" font-family="{MONO}" font-size="11" font-weight="700" fill="{MINT}">MySQL</text>"""

    # 02 Pixloo Wallpaper Studio
    pixloo_schem = f"""  <!-- Minimal geometric phone silhouette + concentric coral shader ripples -->
  <rect x="44" y="141" width="24" height="36" rx="5" fill="{WHITE}" stroke="{TERRACOTTA}" stroke-width="1.4" />
  <rect x="48" y="149" width="16" height="16" rx="2" fill="{TERRACOTTA}" fill-opacity="0.18" stroke="{TERRACOTTA}" stroke-width="1" />
  <circle cx="56" cy="157" r="2.2" fill="{TERRACOTTA}" />
  <path d="M90 144 A19 19 0 0 1 90 174" fill="none" stroke="{TERRACOTTA}" stroke-width="1.4" stroke-linecap="round" opacity="0.85" />
  <path d="M99 139 A26 26 0 0 1 99 179" fill="none" stroke="{TERRACOTTA}" stroke-width="1.3" stroke-linecap="round" opacity="0.52" />
  <path d="M108 135 A32 32 0 0 1 108 183" fill="none" stroke="{TERRACOTTA}" stroke-width="1.1" stroke-linecap="round" opacity="0.28" />
  <text x="132" y="155" font-family="{MONO}" font-size="10.8" font-weight="700" fill="{TERRACOTTA}">0 / 30 / 60+ FPS</text>
  <text x="132" y="171" font-family="{SANS}" font-size="12" font-weight="500" fill="{MUTED}">6 AGSL Shaders &#x00B7; 94 JVM Tests</text>"""

    # 03 Packture International
    packture_schem = f"""  <!-- Precision isometric wireframe box -->
  <g transform="translate(66, 159)">
    <polygon points="0,-16 19,-7 0,2 -19,-7" fill="{WHITE}" stroke="{INDIGO}" stroke-width="1.3" stroke-linejoin="round" />
    <polygon points="-19,-7 0,2 0,18 -19,9" fill="#E0E7FF" stroke="{INDIGO}" stroke-width="1.3" stroke-linejoin="round" />
    <polygon points="19,-7 0,2 0,18 19,9" fill="#C7D2FE" stroke="{INDIGO}" stroke-width="1.3" stroke-linejoin="round" />
  </g>
  <!-- 3 precision color variant nodes -->
  <rect x="116" y="147" width="82" height="24" rx="12" fill="{WHITE}" stroke="{BORDER_SUBTLE}" stroke-width="1" />
  <circle cx="134" cy="159" r="5" fill="none" stroke="{INDIGO}" stroke-width="1.3" />
  <circle cx="134" cy="159" r="2.8" fill="{INDIGO}" />
  <circle cx="157" cy="159" r="4" fill="{CORAL}" />
  <circle cx="180" cy="159" r="4" fill="{MINT}" />
  <text x="216" y="163" font-family="{MONO}" font-size="11" font-weight="700" fill="{INDIGO}">3D Variant Switch</text>"""

    # 04 Kalai Tiles Gallery
    kalai_schem = f"""  <!-- Layered angled architectural planes + precision dot matrix -->
  <g transform="translate(66, 160)">
    <polygon points="-28,6 6,-11 32,0 -2,17" fill="#FDE68A" fill-opacity="0.45" stroke="{AMBER}" stroke-opacity="0.45" stroke-width="1" />
    <polygon points="-28,-2 6,-19 32,-8 -2,9" fill="{WHITE}" stroke="{AMBER}" stroke-width="1.3" stroke-linejoin="round" />
    <path d="M-12 -5 Q2 -12 16 -4" fill="none" stroke="{AMBER}" stroke-width="1.2" opacity="0.6" stroke-linecap="round" />
  </g>
  <g fill="{AMBER}">
    <rect x="112" y="145" width="4.5" height="4.5" rx="1" opacity="0.85" />
    <rect x="122" y="150" width="4.5" height="4.5" rx="1" opacity="0.55" />
    <rect x="118" y="160" width="3.5" height="3.5" rx="0.8" opacity="0.40" />
    <rect x="130" y="143" width="3.5" height="3.5" rx="0.8" opacity="0.30" />
  </g>
  <text x="150" y="155" font-family="{MONO}" font-size="10.8" font-weight="700" fill="{AMBER}">PARTICLE DISSOLVE</text>
  <text x="150" y="171" font-family="{SANS}" font-size="12" font-weight="500" fill="{MUTED}">Custom WebGL &#x00B7; Smooth Scroll</text>"""

    return {
        "work-spring.svg": render_work_card(
            "spring",
            COBALT,
            COBALT_SOFT,
            "01 · JAVA FULL-STACK",
            "Spring Boot CRUD Platform",
            "Full-stack RESTful application built with",
            "Spring Boot, JPA/Hibernate, MySQL & React.",
            spring_schem,
            ["Java", "Spring Boot", "React", "MySQL"],
            show_arrow=False,
        ),
        "work-pixloo.svg": render_work_card(
            "pixloo",
            TERRACOTTA,
            TERRACOTTA_SOFT,
            "02 · ANDROID · GPU SHADERS",
            "Pixloo Wallpaper Studio",
            "Hardware-accelerated wallpaper engine with",
            "6 AGSL shaders, 30/60 FPS & 94 unit tests.",
            pixloo_schem,
            ["Kotlin", "Compose", "AGSL", "Lottie"],
            show_arrow=True,
        ),
        "work-packture.svg": render_work_card(
            "packture",
            INDIGO,
            INDIGO_SOFT,
            "03 · CLIENT 3D PLATFORM",
            "Packture International",
            "Production B2B packaging catalog featuring",
            "live 3D models, variants & smart filtering.",
            packture_schem,
            ["React", "3D WebGL", "Variants", "UI/UX"],
            show_arrow=True,
        ),
        "work-kalai.svg": render_work_card(
            "kalai",
            AMBER,
            AMBER_SOFT,
            "04 · 3D WEBGL SHOWROOM",
            "Kalai Tiles Gallery",
            "Interactive luxury showroom featuring",
            "particle-dissolve 3D marble & shaders.",
            kalai_schem,
            ["Three.js", "WebGL", "GSAP", "Lenis"],
            show_arrow=False,
        ),
    }


def render_section_divider_lab() -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="840" height="44" viewBox="0 0 840 44" role="img" aria-label="Separate Chapter — The Vibe Coding &amp; Creative Lab">
  <defs>
    <linearGradient id="div-left" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#E4E4E7" stop-opacity="0" />
      <stop offset="100%" stop-color="#C4B5FD" stop-opacity="0.9" />
    </linearGradient>
    <linearGradient id="div-right" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#C4B5FD" stop-opacity="0.9" />
      <stop offset="100%" stop-color="#E4E4E7" stop-opacity="0" />
    </linearGradient>
  </defs>
  <line x1="0" y1="22" x2="196" y2="22" stroke="url(#div-left)" stroke-width="1.2" />
  <line x1="644" y1="22" x2="840" y2="22" stroke="url(#div-right)" stroke-width="1.2" />
  <rect x="206" y="7" width="428" height="30" rx="15" fill="#F5F3FF" stroke="#C4B5FD" stroke-width="1.1" />
  <text x="420" y="26" text-anchor="middle" font-family="{MONO}" font-size="11.5" font-weight="700" letter-spacing="0.9" fill="{VIOLET_DEEP}">&#x2726;  SEPARATE CHAPTER  //  THE VIBE CODING &amp; CREATIVE LAB  &#x2726;</text>
</svg>
"""


def render_vibe_coding_lab() -> str:
    tiles = [
        (
            26,
            VIOLET,
            "01 · AI VIBE CODING",
            "Rapid Prototyping",
            "Antigravity prompt-to-code",
            "loops for React, Three.js",
            "& Android studio builds.",
            # Custom geometric prompt/spark icon
            f'<path d="M11 3 L13 8.5 L18.5 10.5 L13 12.5 L11 18 L9 12.5 L3.5 10.5 L9 8.5 Z" fill="{VIOLET}" fill-opacity="0.18" stroke="{VIOLET}" stroke-width="1.5" stroke-linejoin="round" />',
        ),
        (
            227,
            COBALT,
            "02 · SHADERS & GLASS",
            "GPU Visual Craft",
            "Custom WebGL liquid-wave",
            "buttons, specular glints",
            "& AGSL ripple shaders.",
            # Custom geometric wave/prism icon
            f'<path d="M3 13 Q7 6 11 13 T19 13" fill="none" stroke="{COBALT}" stroke-width="1.8" stroke-linecap="round" />'
            f'<path d="M3 8 Q7 1 11 8 T19 8" fill="none" stroke="{COBALT}" stroke-opacity="0.45" stroke-width="1.5" stroke-linecap="round" />',
        ),
        (
            428,
            TERRACOTTA,
            "03 · 3D & MOTION",
            "Brand Sequences",
            "Cinema 4D-style intros,",
            "calligraphy reveals &",
            "living architectural scenes.",
            # Custom isometric diamond cube icon
            f'<polygon points="11,2.5 18.5,6.8 18.5,14.8 11,19 3.5,14.8 3.5,6.8" fill="{TERRACOTTA}" fill-opacity="0.12" stroke="{TERRACOTTA}" stroke-width="1.5" stroke-linejoin="round" />'
            f'<path d="M3.5 6.8 L11 11 L18.5 6.8 M11 11 V19" fill="none" stroke="{TERRACOTTA}" stroke-width="1.3" />',
        ),
        (
            629,
            MINT,
            "04 · MICRO-UI",
            "Tactile Interfaces",
            "Vernier ruler dials, 60 FPS",
            "Lottie handoffs & calm",
            "zero-clutter light themes.",
            # Custom precision dial ticks icon
            f'<line x1="3" y1="14" x2="3" y2="9" stroke="{MINT}" stroke-width="1.5" stroke-linecap="round" />'
            f'<line x1="7" y1="14" x2="7" y2="10.5" stroke="{MINT}" stroke-width="1.3" stroke-linecap="round" />'
            f'<line x1="11" y1="16" x2="11" y2="6" stroke="{MINT}" stroke-width="2" stroke-linecap="round" />'
            f'<line x1="15" y1="14" x2="15" y2="10.5" stroke="{MINT}" stroke-width="1.3" stroke-linecap="round" />'
            f'<line x1="19" y1="14" x2="19" y2="9" stroke="{MINT}" stroke-width="1.5" stroke-linecap="round" />',
        ),
    ]

    tiles_svg = []
    for x, accent, eyebrow, heading, l1, l2, l3, icon in tiles:
        tiles_svg.append(
            f'  <g filter="url(#lab-tile-sh)">\n'
            f'    <rect x="{x}" y="132" width="185" height="146" rx="14" fill="{WHITE}" stroke="#E5E0EE" stroke-width="1" />\n'
            f'  </g>\n'
            f'  <g transform="translate({x + 15}, 148)">{icon}</g>\n'
            f'  <text x="{x + 16}" y="185" font-family="{MONO}" font-size="9.6" font-weight="700" letter-spacing="0.5" fill="{accent}">{escape(eyebrow)}</text>\n'
            f'  <text x="{x + 16}" y="206" font-family="{SANS}" font-size="14.5" font-weight="700" fill="{INK}">{escape(heading)}</text>\n'
            f'  <text x="{x + 16}" y="229" font-family="{SANS}" font-size="12.2" fill="{MUTED}">{escape(l1)}</text>\n'
            f'  <text x="{x + 16}" y="246" font-family="{SANS}" font-size="12.2" fill="{MUTED}">{escape(l2)}</text>\n'
            f'  <text x="{x + 16}" y="263" font-family="{SANS}" font-size="12.2" fill="{MUTED}">{escape(l3)}</text>'
        )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="840" height="304" viewBox="0 0 840 304" role="img" aria-label="Vibe Coding and Creative R&amp;D Lab">
  <defs>
    <clipPath id="lab-clip">
      <rect x="0.75" y="0.75" width="838.5" height="302.5" rx="22" />
    </clipPath>
    <linearGradient id="lab-bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#FAF7FF" />
      <stop offset="52%" stop-color="#FFF7F4" />
      <stop offset="100%" stop-color="#F0FDFA" />
    </linearGradient>
    <radialGradient id="orb-iris" cx="0.08" cy="0.14" r="0.45">
      <stop offset="0%" stop-color="{IRIS}" stop-opacity="0.14" />
      <stop offset="100%" stop-color="#FAF7FF" stop-opacity="0" />
    </radialGradient>
    <radialGradient id="orb-coral" cx="0.92" cy="0.22" r="0.42">
      <stop offset="0%" stop-color="{CORAL}" stop-opacity="0.13" />
      <stop offset="100%" stop-color="#FFF7F4" stop-opacity="0" />
    </radialGradient>
    <filter id="lab-tile-sh" x="-10%" y="-10%" width="120%" height="130%">
      <feDropShadow dx="0" dy="5" stdDeviation="8" flood-color="#312E81" flood-opacity="0.06" />
    </filter>
    <style>
      @keyframes labCaret {{
        0%, 49% {{ opacity: 1; }}
        50%, 100% {{ opacity: 0; }}
      }}
      @keyframes orbDrift {{
        0%, 100% {{ opacity: 0.82; }}
        50% {{ opacity: 1.0; }}
      }}
      .lab-caret {{ animation: labCaret 1.05s steps(1, end) infinite; }}
      .lab-orb {{ animation: orbDrift 5s ease-in-out infinite; }}
    </style>
  </defs>

  <g clip-path="url(#lab-clip)">
    <rect x="0" y="0" width="840" height="304" fill="url(#lab-bg)" />
    <rect class="lab-orb" x="0" y="0" width="840" height="304" fill="url(#orb-iris)" />
    <rect class="lab-orb" x="0" y="0" width="840" height="304" fill="url(#orb-coral)" />
  </g>
  <rect x="0.75" y="0.75" width="838.5" height="302.5" rx="22" fill="none" stroke="#E2D9F3" stroke-width="1.5" />

  <!-- Top Header Strip -->
  <text x="26" y="48" font-family="{SANS}" font-size="25" font-weight="800" letter-spacing="-0.6" fill="{HEADING}">Vibe Coding &amp; Creative R&amp;D</text>
  <text x="26" y="76" font-family="{SANS}" font-size="14" font-weight="400" fill="{MUTED}">Outside structured Java backends, I pair AI-native workflows with shaders &amp;</text>
  <text x="26" y="96" font-family="{SANS}" font-size="14" font-weight="400" fill="{MUTED}">motion to turn bold ideas into living interfaces fast.</text>

  <!-- Right Glass Prompt Pill -->
  <g filter="url(#lab-tile-sh)">
    <rect x="572" y="28" width="242" height="40" rx="20" fill="{WHITE}" stroke="#C4B5FD" stroke-width="1.2" />
  </g>
  <circle cx="592" cy="48" r="4" fill="{VIOLET}" />
  <text x="606" y="52" font-family="{MONO}" font-size="11.5" font-weight="700" fill="{HEADING}">prompt &#x2192; prototype &#x2192; ship<tspan class="lab-caret" fill="{VIOLET}">_</tspan></text>

{chr(10).join(tiles_svg)}
</svg>
"""


def render_footer_studio() -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="840" height="92" viewBox="0 0 840 92" role="img" aria-label="Ganesh M — Open to Java Full-Stack Roles and Creative Builds">
  <defs>
    <clipPath id="ft-clip">
      <rect x="0.5" y="0.5" width="839" height="91" rx="16" />
    </clipPath>
    <linearGradient id="ft-bar" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{COBALT}" />
      <stop offset="55%" stop-color="{IRIS}" />
      <stop offset="100%" stop-color="{TERRACOTTA}" />
    </linearGradient>
  </defs>

  <g clip-path="url(#ft-clip)">
    <rect x="0" y="0" width="840" height="92" fill="{WHITE}" />
    <rect x="0" y="0" width="840" height="2.5" fill="url(#ft-bar)" />
  </g>
  <rect x="0.5" y="0.5" width="839" height="91" rx="16" fill="none" stroke="{BORDER}" stroke-width="1" />

  <text x="32" y="42" font-family="{SANS}" font-size="16" font-weight="700" fill="{INK}">Ganesh M</text>
  <text x="32" y="64" font-family="{SANS}" font-size="13.5" font-weight="400" fill="{META}">Java Full-Stack Developer  &#x00B7;  Creative Technologist</text>

  <text x="808" y="51" text-anchor="end" font-family="{SANS}" font-size="13.5" font-weight="600" fill="{COBALT}">Open to Java Full-Stack roles &amp; ambitious builds  &#x2192;</text>
</svg>
"""


def validate_and_write(path: Path, svg: str) -> None:
    try:
        ET.fromstring(svg)
    except ET.ParseError as exc:
        raise RuntimeError(f"XML validation failed for {path.name}: {exc}") from exc
    path.write_text(svg, encoding="utf-8")
    print(f"Validated & wrote {path.name} ({len(svg)} bytes)")


def main() -> None:
    root = Path(__file__).resolve().parent.parent
    assets = root / "assets"
    assets.mkdir(parents=True, exist_ok=True)

    outputs: dict[str, str] = {
        "hero-banner.svg": render_hero_banner(),
        "fullstack-core.svg": render_fullstack_core(),
        "section-divider-lab.svg": render_section_divider_lab(),
        "vibe-coding-lab.svg": render_vibe_coding_lab(),
        "footer-studio.svg": render_footer_studio(),
    }
    outputs.update(build_work_cards())

    for name, svg in outputs.items():
        validate_and_write(assets / name, svg)


if __name__ == "__main__":
    main()
