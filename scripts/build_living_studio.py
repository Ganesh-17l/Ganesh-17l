#!/usr/bin/env python3
"""
Build the living, light-mode, character-driven Creative Engineering Studio SVG suite
for Ganesh-17l's GitHub Profile (https://github.com/Ganesh-17l/Ganesh-17l).

All animations use GitHub-safe CSS @keyframes and SVG SMIL (<animate>, <animateTransform>,
<animateMotion>) with zero <script> tags. Every output is XML-validated via ElementTree.
"""

from __future__ import annotations

from pathlib import Path
from xml.sax.saxutils import escape
import xml.etree.ElementTree as ET

# Sunlit Porcelain Studio Palette
PORCELAIN = "#FAF7F2"
WHITE = "#FFFFFF"
BORDER = "#E8DFD5"
BORDER_LIGHT = "#EAE1D8"
INK = "#1C1917"
SLATE = "#57504B"
MUTED = "#78716C"

CORAL = "#F06449"
CORAL_SOFT = "#FFF0EB"
CORAL_DEEP = "#D94E34"
COBALT = "#3B82F6"
COBALT_DEEP = "#2563EB"
COBALT_SOFT = "#EFF6FF"
MINT = "#10B981"
MINT_DEEP = "#059669"
MINT_SOFT = "#ECFDF5"
HONEY = "#F59E0B"
HONEY_DEEP = "#D97706"
HONEY_SOFT = "#FEF9EE"
IRIS = "#8B5CF6"
IRIS_DEEP = "#6D28D9"
IRIS_SOFT = "#F5F3FF"

SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', 'Inter', Helvetica, Arial, sans-serif"
MONO = "'JetBrains Mono', 'SFMono-Regular', Consolas, monospace"


def render_inline_pills(pills: list[tuple[str, str]], cx: float, y: float, font_size: float = 10.5, gap: float = 6.0) -> str:
    """Render a centered horizontal row of crisp rounded pills around cx."""
    widths = [max(46, int(len(text) * (font_size * 0.62) + 18)) for text, _ in pills]
    total_w = sum(widths) + gap * (len(pills) - 1)
    cur_x = cx - total_w / 2.0
    parts = []
    for (text, stroke), w in zip(pills, widths):
        parts.append(
            f'  <rect x="{cur_x:.1f}" y="{y:.1f}" width="{w}" height="22" rx="11" fill="{WHITE}" stroke="{stroke}" stroke-width="1" />\n'
            f'  <text x="{cur_x + w / 2.0:.1f}" y="{y + 14.6:.1f}" text-anchor="middle" font-family="{SANS}" font-size="{font_size}" font-weight="600" fill="{INK}">{escape(text)}</text>'
        )
        cur_x += w + gap
    return "\n".join(parts)


def render_hero_studio_scene() -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="840" height="310" viewBox="0 0 840 310" role="img" aria-label="I'm Ganesh — Java Full-Stack Developer Studio">
  <defs>
    <clipPath id="hero-stage-clip">
      <rect x="0.75" y="0.75" width="838.5" height="308.5" rx="24" />
    </clipPath>
    <linearGradient id="sun-beam" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#FFFBEB" stop-opacity="0.55" />
      <stop offset="55%" stop-color="#FFFFFF" stop-opacity="0.16" />
      <stop offset="100%" stop-color="#FFFFFF" stop-opacity="0" />
    </linearGradient>
    <linearGradient id="blob-peach" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#FFD4C2" stop-opacity="0.58" />
      <stop offset="100%" stop-color="#FFEAE2" stop-opacity="0.10" />
    </linearGradient>
    <linearGradient id="blob-sky" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#CFE4FF" stop-opacity="0.50" />
      <stop offset="100%" stop-color="#DCFCE7" stop-opacity="0.16" />
    </linearGradient>
    <linearGradient id="laptop-shell" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#F8FAFC" />
      <stop offset="100%" stop-color="#DDE3EC" />
    </linearGradient>
    <linearGradient id="hoodie-grad" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#FF7D63" />
      <stop offset="100%" stop-color="#E5563B" />
    </linearGradient>
    <filter id="hero-soft-sh" x="-20%" y="-20%" width="140%" height="150%">
      <feDropShadow dx="0" dy="8" stdDeviation="10" flood-color="#47362C" flood-opacity="0.10" />
    </filter>
    <style>
      @keyframes waveHand {{
        0%, 100% {{ transform: rotate(-14deg); }}
        50% {{ transform: rotate(16deg); }}
      }}
      @keyframes brushPulse {{
        0%, 100% {{ stroke-dashoffset: 0; opacity: 0.92; }}
        50% {{ stroke-dashoffset: 6; opacity: 1; }}
      }}
      .wave-glyph {{
        transform-box: fill-box;
        transform-origin: 70% 80%;
        animation: waveHand 1.5s ease-in-out infinite;
      }}
      .brush-line {{
        stroke-dasharray: 185 8;
        animation: brushPulse 3.6s ease-in-out infinite;
      }}
    </style>
  </defs>

  <g clip-path="url(#hero-stage-clip)">
    <rect x="0" y="0" width="840" height="310" fill="{PORCELAIN}" />

    <!-- Drifting Pastel Ambient Blobs -->
    <g>
      <circle cx="712" cy="84" r="145" fill="url(#blob-peach)" />
      <animateTransform attributeName="transform" type="translate" values="0 0; -14 10; 0 0" dur="10s" repeatCount="indefinite" />
    </g>
    <g>
      <circle cx="520" cy="272" r="138" fill="url(#blob-sky)" />
      <animateTransform attributeName="transform" type="translate" values="0 0; 16 -10; 0 0" dur="12s" repeatCount="indefinite" />
    </g>

    <!-- Sunlit Diagonal Light Beams -->
    <polygon points="430,0 590,0 380,310 210,310" fill="url(#sun-beam)" opacity="0.25" />
    <polygon points="620,0 740,0 540,310 430,310" fill="url(#sun-beam)" opacity="0.22" />
  </g>
  <rect x="0.75" y="0.75" width="838.5" height="308.5" rx="24" fill="none" stroke="{BORDER}" stroke-width="1.5" />

  <!-- ================= LEFT COLUMN: HUMAN, CLEAR, ALIVE ================= -->
  <!-- Greeting Pill with Rocking Wave Glyph -->
  <rect x="44" y="38" width="256" height="32" rx="16" fill="{CORAL_SOFT}" stroke="#F8D2C6" stroke-width="1" />
  <g transform="translate(56, 45)">
    <g>
      <animateTransform attributeName="transform" type="rotate" values="-14 10 13; 16 10 13; -14 10 13" dur="1.4s" repeatCount="indefinite" />
      <path d="M5 13 C3 10.5 2.5 7 4.2 5.2 C5.2 4.2 6.8 5.4 7.3 7 L6.5 3.6 C6.3 2.1 8.4 1.8 8.9 3.3 L9.6 6.2 L10.2 3.4 C10.6 2 12.6 2.5 12.2 4.1 L11.5 7.4 L12.9 5.5 C13.8 4.4 15.2 5.6 14.3 7.2 L11.4 13.5 C10.2 15.6 6.8 15.5 5 13 Z" fill="{CORAL}" stroke="{CORAL_DEEP}" stroke-width="0.6" stroke-linejoin="round" />
    </g>
  </g>
  <text x="80" y="58" font-family="{MONO}" font-size="11" font-weight="700" letter-spacing="0.8" fill="{CORAL_DEEP}">HELLO WORLD  &#x00B7;  OPEN TO BUILD</text>

  <!-- Big Expressive Headline -->
  <text x="44" y="128" font-family="{SANS}" font-size="46" font-weight="800" letter-spacing="-1.4" fill="{INK}">I'm Ganesh.</text>
  <path class="brush-line" d="M122 138 Q166 146 212 138 T306 139" fill="none" stroke="{CORAL}" stroke-width="4" stroke-linecap="round" />

  <!-- Proud Primary Identity -->
  <text x="44" y="172" font-family="{SANS}" font-size="19.5" font-weight="700" letter-spacing="-0.2" fill="{COBALT_DEEP}">Java Full-Stack Developer</text>

  <!-- Warm 2-Line Human Caption -->
  <text x="44" y="204" font-family="{SANS}" font-size="14.5" font-weight="400" fill="{SLATE}">Engineering rock-solid Spring Boot &amp; React systems &#x2014;</text>
  <text x="44" y="226" font-family="{SANS}" font-size="14.5" font-weight="400" fill="{SLATE}">and bringing interfaces to life with 3D, shaders &amp; motion.</text>

  <!-- Minimal Live Status Ribbon -->
  <g>
    <circle cx="51" cy="266" r="4" fill="{MINT}">
      <animate attributeName="opacity" values="1;0.35;1" dur="2.1s" repeatCount="indefinite" />
    </circle>
    <circle cx="51" cy="266" r="7" fill="none" stroke="{MINT}" stroke-width="1.3">
      <animate attributeName="r" values="4;10" dur="2.1s" repeatCount="indefinite" />
      <animate attributeName="opacity" values="0.7;0" dur="2.1s" repeatCount="indefinite" />
    </circle>
  </g>
  <text x="66" y="270.5" font-family="{SANS}" font-size="12.8" font-weight="600" fill="#6B625B">Tamil Nadu, India  &#x2022;  Spring Boot &#x00B7; React &#x00B7; Kotlin &#x00B7; 3D</text>

  <!-- ================= RIGHT COLUMN: LIVING STUDIO CHARACTER DIORAMA ================= -->
  <!-- Subtle Floor Shadow under Floating Desk -->
  <ellipse cx="656" cy="260" rx="134" ry="12" fill="#9A897A" opacity="0.16" />

  <!-- Cute Breathing Studio Coder Character (Behind Desk) -->
  <g>
    <animateTransform attributeName="transform" type="translate" values="0 0; 0 -4.5; 0 0" dur="3.4s" repeatCount="indefinite" />

    <!-- Cozy Coral Hoodie Body -->
    <path d="M588 228 C588 168 704 168 704 228 Z" fill="url(#hoodie-grad)" stroke="#D94E34" stroke-width="1.2" />
    <!-- Hoodie Collar Arc & Strings -->
    <path d="M622 184 Q646 198 670 184" fill="none" stroke="#FFF0EB" stroke-width="3" stroke-linecap="round" opacity="0.78" />
    <line x1="636" y1="194" x2="635" y2="210" stroke="#FFF0EB" stroke-width="2" stroke-linecap="round" opacity="0.7" />
    <line x1="656" y1="194" x2="657" y2="210" stroke="#FFF0EB" stroke-width="2" stroke-linecap="round" opacity="0.7" />

    <!-- Studio Headphones Band & Earcups -->
    <path d="M598 142 C594 86 698 86 694 142" fill="none" stroke="#1C1917" stroke-width="6.5" stroke-linecap="round" />
    <rect x="586" y="128" width="16" height="32" rx="8" fill="{COBALT}" stroke="#1C1917" stroke-width="1.5" />
    <rect x="690" y="128" width="16" height="32" rx="8" fill="{COBALT}" stroke="#1C1917" stroke-width="1.5" />

    <!-- Matte-White Rounded Head -->
    <g filter="url(#hero-soft-sh)">
      <rect x="598" y="98" width="96" height="82" rx="38" fill="{WHITE}" stroke="#E6DCD2" stroke-width="1.6" />
    </g>
    <!-- Soft Rosy Cheeks -->
    <ellipse cx="617" cy="151" rx="7.5" ry="4.5" fill="#FECACA" opacity="0.75" />
    <ellipse cx="675" cy="151" rx="7.5" ry="4.5" fill="#FECACA" opacity="0.75" />

    <!-- Expressive Blinking Pill Eyes -->
    <rect x="625" y="131" width="9" height="15" rx="4.5" fill="{INK}">
      <animate attributeName="height" values="15;15;1.6;15;15" keyTimes="0;0.84;0.88;0.92;1" dur="3.6s" repeatCount="indefinite" />
      <animate attributeName="y" values="131;131;137.7;131;131" keyTimes="0;0.84;0.88;0.92;1" dur="3.6s" repeatCount="indefinite" />
    </rect>
    <circle cx="628" cy="135.5" r="2" fill="{WHITE}">
      <animate attributeName="opacity" values="1;1;0;1;1" keyTimes="0;0.84;0.88;0.92;1" dur="3.6s" repeatCount="indefinite" />
    </circle>

    <rect x="658" y="131" width="9" height="15" rx="4.5" fill="{INK}">
      <animate attributeName="height" values="15;15;1.6;15;15" keyTimes="0;0.84;0.88;0.92;1" dur="3.6s" repeatCount="indefinite" />
      <animate attributeName="y" values="131;131;137.7;131;131" keyTimes="0;0.84;0.88;0.92;1" dur="3.6s" repeatCount="indefinite" />
    </rect>
    <circle cx="661" cy="135.5" r="2" fill="{WHITE}">
      <animate attributeName="opacity" values="1;1;0;1;1" keyTimes="0;0.84;0.88;0.92;1" dur="3.6s" repeatCount="indefinite" />
    </circle>

    <!-- Friendly Happy Smile -->
    <path d="M638 156 Q646 164 654 156" fill="none" stroke="{INK}" stroke-width="2.6" stroke-linecap="round" />
  </g>

  <!-- Floating Rounded Desk Platform -->
  <g filter="url(#hero-soft-sh)">
    <rect x="524" y="226" width="264" height="18" rx="9" fill="{WHITE}" stroke="{BORDER}" stroke-width="1.4" />
    <rect x="536" y="236" width="240" height="4" rx="2" fill="#EDE3D9" opacity="0.6" />
  </g>

  <!-- Sleek Silver Laptop -->
  <g filter="url(#hero-soft-sh)">
    <rect x="602" y="182" width="88" height="48" rx="8" fill="url(#laptop-shell)" stroke="#CBD5E1" stroke-width="1.4" />
    <circle cx="646" cy="206" r="6.5" fill="{WHITE}" stroke="{COBALT}" stroke-width="1.4" />
    <circle cx="646" cy="206" r="2.6" fill="{COBALT}">
      <animate attributeName="opacity" values="0.6;1;0.6" dur="2.2s" repeatCount="indefinite" />
    </circle>
  </g>
  <rect x="594" y="225" width="104" height="6" rx="3" fill="#CBD5E1" />

  <!-- Cute Alternating Typing Hands on Keyboard -->
  <g>
    <rect x="606" y="216" width="18" height="13" rx="6.5" fill="{WHITE}" stroke="#E6DCD2" stroke-width="1.3" />
    <animateTransform attributeName="transform" type="translate" values="0 0; 0 -3.2; 0 0; 0 -1; 0 0" dur="0.72s" repeatCount="indefinite" />
  </g>
  <g>
    <rect x="668" y="216" width="18" height="13" rx="6.5" fill="{WHITE}" stroke="#E6DCD2" stroke-width="1.3" />
    <animateTransform attributeName="transform" type="translate" values="0 -2.6; 0 0; 0 -3.2; 0 0; 0 -2.6" dur="0.68s" repeatCount="indefinite" />
  </g>

  <!-- Steaming Java Coffee Mug -->
  <g transform="translate(722, 196)">
    <!-- 3 Rising Coral Steam Curls -->
    <path d="M8 -4 Q4 -12 8 -20 T8 -34" fill="none" stroke="{CORAL}" stroke-width="2" stroke-linecap="round" opacity="0">
      <animate attributeName="opacity" values="0;0.75;0" dur="2.4s" begin="0s" repeatCount="indefinite" />
      <animateTransform attributeName="transform" type="translate" values="0 4; 0 -10" dur="2.4s" begin="0s" repeatCount="indefinite" />
    </path>
    <path d="M16 -2 Q20 -10 16 -18 T16 -32" fill="none" stroke="{CORAL}" stroke-width="2" stroke-linecap="round" opacity="0">
      <animate attributeName="opacity" values="0;0.7;0" dur="2.4s" begin="0.8s" repeatCount="indefinite" />
      <animateTransform attributeName="transform" type="translate" values="0 4; 0 -10" dur="2.4s" begin="0.8s" repeatCount="indefinite" />
    </path>
    <path d="M24 -5 Q20 -13 24 -21 T24 -33" fill="none" stroke="{HONEY}" stroke-width="1.8" stroke-linecap="round" opacity="0">
      <animate attributeName="opacity" values="0;0.65;0" dur="2.4s" begin="1.6s" repeatCount="indefinite" />
      <animateTransform attributeName="transform" type="translate" values="0 4; 0 -10" dur="2.4s" begin="1.6s" repeatCount="indefinite" />
    </path>
    <!-- Mug Handle & Body -->
    <path d="M30 8 C38 8 38 22 30 22" fill="none" stroke="#E5D9CD" stroke-width="3.2" stroke-linecap="round" />
    <rect x="0" y="0" width="32" height="31" rx="7" fill="{WHITE}" stroke="#E5D9CD" stroke-width="1.4" />
    <rect x="0" y="11" width="32" height="7" fill="{CORAL}" opacity="0.88" />
  </g>

  <!-- 3 Orbiting Floating Creative Artifacts -->
  <!-- 1: {{ Java }} Pill -->
  <g>
    <animateTransform attributeName="transform" type="translate" values="0 0; 0 -8; 0 0" dur="4.2s" repeatCount="indefinite" />
    <g filter="url(#hero-soft-sh)">
      <rect x="504" y="100" width="76" height="30" rx="15" fill="{WHITE}" stroke="{COBALT}" stroke-opacity="0.48" stroke-width="1.4" />
      <text x="542" y="119" text-anchor="middle" font-family="{MONO}" font-size="12" font-weight="700" fill="{COBALT_DEEP}">{{ Java }}</text>
    </g>
  </g>

  <!-- 2: Glossy Mini 3D Isometric Cube -->
  <g>
    <animateTransform attributeName="transform" type="translate" values="0 0; 0 7; 0 0" dur="3.8s" repeatCount="indefinite" />
    <g transform="translate(762, 92)" filter="url(#hero-soft-sh)">
      <polygon points="0,-24 22,-12 0,0 -22,-12" fill="#EFF6FF" stroke="{COBALT}" stroke-width="1.5" stroke-linejoin="round" />
      <polygon points="-22,-12 0,0 0,24 -22,12" fill="#BFDBFE" stroke="{COBALT}" stroke-width="1.5" stroke-linejoin="round" />
      <polygon points="22,-12 0,0 0,24 22,12" fill="#A7F3D0" stroke="{MINT}" stroke-width="1.5" stroke-linejoin="round" />
      <polygon points="0,-16 11,-10 0,-4 -11,-10" fill="none" stroke="{WHITE}" stroke-width="1.2" opacity="0.95" />
    </g>
  </g>

  <!-- 3: Warm Coral Rotating Sparkle Star -->
  <g>
    <animateTransform attributeName="transform" type="translate" values="0 0; 0 -6; 0 0" dur="3.2s" repeatCount="indefinite" />
    <g transform="translate(548, 184)">
      <path d="M0 -13 Q3 -3 13 0 Q3 3 0 13 Q-3 3 -13 0 Q-3 -3 0 -13 Z" fill="{CORAL}">
        <animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="9s" repeatCount="indefinite" />
      </path>
    </g>
  </g>
</svg>
"""


def render_java_fullstack_machine() -> str:
    fe_pills = render_inline_pills(
        [("React", "#F7CFC2"), ("JavaScript", "#F7CFC2"), ("HTML/CSS", "#F7CFC2")],
        cx=139,
        y=170,
        font_size=9.5,
        gap=4.0,
    )
    core_pills_1 = render_inline_pills(
        [("Java", "#BFDBFE"), ("Spring Boot", "#BFDBFE")],
        cx=420,
        y=156,
        font_size=10.2,
        gap=6.0,
    )
    core_pills_2 = render_inline_pills(
        [("REST", "#BFDBFE"), ("JPA / Hibernate", "#BFDBFE")],
        cx=420,
        y=183,
        font_size=10.2,
        gap=6.0,
    )
    db_pills_1 = render_inline_pills(
        [("MySQL", "#A7F3D0"), ("Python", "#A7F3D0"), ("Git", "#A7F3D0")],
        cx=701,
        y=156,
        font_size=10.2,
        gap=5.0,
    )
    db_pills_2 = render_inline_pills(
        [("Maven", "#A7F3D0"), ("Postman", "#A7F3D0")],
        cx=701,
        y=183,
        font_size=10.2,
        gap=6.0,
    )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="840" height="258" viewBox="0 0 840 258" role="img" aria-label="How My Java Full-Stack Engine Runs">
  <defs>
    <clipPath id="machine-clip">
      <rect x="0.75" y="0.75" width="838.5" height="256.5" rx="22" />
    </clipPath>
    <pattern id="machine-dots" width="18" height="18" patternUnits="userSpaceOnUse">
      <circle cx="9" cy="9" r="0.95" fill="#DFD5CA" opacity="0.52" />
    </pattern>
    <path id="tube-1" d="M244 138 C268 138 286 122 312 132" />
    <path id="tube-2" d="M528 132 C554 122 572 138 596 138" />
    <filter id="pod-sh" x="-10%" y="-10%" width="120%" height="130%">
      <feDropShadow dx="0" dy="6" stdDeviation="8" flood-color="#1C1917" flood-opacity="0.06" />
    </filter>
  </defs>

  <g clip-path="url(#machine-clip)">
    <rect x="0" y="0" width="840" height="258" fill="{WHITE}" />
    <rect x="0" y="0" width="840" height="258" fill="url(#machine-dots)" />
  </g>
  <rect x="0.75" y="0.75" width="838.5" height="256.5" rx="22" fill="none" stroke="{BORDER_LIGHT}" stroke-width="1.5" />

  <!-- Top Header -->
  <text x="34" y="39" font-family="{SANS}" font-size="20" font-weight="800" letter-spacing="-0.4" fill="{INK}">How My Java Full-Stack Engine Runs</text>
  <rect x="650" y="20" width="156" height="26" rx="13" fill="{COBALT_SOFT}" stroke="#BFDBFE" stroke-width="1" />
  <circle cx="666" cy="33" r="3.6" fill="{COBALT_DEEP}">
    <animate attributeName="opacity" values="1;0.3;1" dur="1.8s" repeatCount="indefinite" />
  </circle>
  <text x="678" y="36.8" font-family="{MONO}" font-size="10.2" font-weight="700" letter-spacing="0.6" fill="{COBALT_DEEP}">LIVE ARCHITECTURE</text>

  <!-- Curved Data Tubes + Glowing Orbs (SMIL animateMotion) -->
  <use href="#tube-1" fill="none" stroke="#E2E8F0" stroke-width="7" stroke-linecap="round" />
  <use href="#tube-1" fill="none" stroke="{COBALT}" stroke-width="1.5" stroke-dasharray="5 5" opacity="0.55" />
  <circle r="5" fill="{CORAL}" stroke="{WHITE}" stroke-width="1.5">
    <animateMotion dur="2.0s" begin="-0.3s" repeatCount="indefinite">
      <mpath href="#tube-1" />
    </animateMotion>
  </circle>
  <circle r="4.5" fill="{COBALT}" stroke="{WHITE}" stroke-width="1.5">
    <animateMotion dur="2.0s" begin="-1.3s" repeatCount="indefinite">
      <mpath href="#tube-1" />
    </animateMotion>
  </circle>

  <use href="#tube-2" fill="none" stroke="#E2E8F0" stroke-width="7" stroke-linecap="round" />
  <use href="#tube-2" fill="none" stroke="{MINT}" stroke-width="1.5" stroke-dasharray="5 5" opacity="0.55" />
  <circle r="5" fill="{MINT}" stroke="{WHITE}" stroke-width="1.5">
    <animateMotion dur="2.1s" begin="-0.4s" repeatCount="indefinite">
      <mpath href="#tube-2" />
    </animateMotion>
  </circle>
  <circle r="4.5" fill="{HONEY}" stroke="{WHITE}" stroke-width="1.5">
    <animateMotion dur="2.1s" begin="-1.45s" repeatCount="indefinite">
      <mpath href="#tube-2" />
    </animateMotion>
  </circle>

  <!-- ================= STATION 1: FRONTEND STUDIO ================= -->
  <g filter="url(#pod-sh)">
    <rect x="34" y="76" width="210" height="136" rx="18" fill="#FFF5F0" stroke="#F7CFC2" stroke-width="1.4" />
  </g>
  <!-- Cute Mini Browser Window with Animated UI Bar -->
  <rect x="74" y="88" width="130" height="44" rx="8" fill="{WHITE}" stroke="#F3C7B8" stroke-width="1.3" />
  <circle cx="85" cy="96" r="2.2" fill="{CORAL}" />
  <circle cx="93" cy="96" r="2.2" fill="{HONEY}" />
  <circle cx="101" cy="96" r="2.2" fill="{MINT}" />
  <line x1="74" y1="102" x2="204" y2="102" stroke="#FDE5DD" stroke-width="1" />
  <rect x="82" y="108" width="38" height="16" rx="4" fill="#FFE7DF" />
  <rect x="125" y="108" width="68" height="6" rx="3" fill="{CORAL}" opacity="0.72">
    <animate attributeName="width" values="36;70;36" dur="2.6s" repeatCount="indefinite" />
  </rect>
  <rect x="125" y="118" width="46" height="6" rx="3" fill="#CBD5E1" />
  <text x="139" y="156" text-anchor="middle" font-family="{SANS}" font-size="15.5" font-weight="800" fill="{INK}">Frontend UI</text>
{fe_pills}

  <!-- ================= STATION 2: JAVA & SPRING BOOT CORE (HERO POD) ================= -->
  <!-- Cute Mini-Mascot Peeking Over Top Edge -->
  <g>
    <animateTransform attributeName="transform" type="translate" values="0 0; 0 -3; 0 0" dur="3.0s" repeatCount="indefinite" />
    <rect x="394" y="52" width="52" height="34" rx="17" fill="{WHITE}" stroke="{COBALT}" stroke-width="1.6" />
    <rect x="408" y="62" width="5.5" height="8" rx="2.75" fill="{INK}">
      <animate attributeName="height" values="8;8;1.2;8;8" keyTimes="0;0.82;0.87;0.92;1" dur="3.4s" repeatCount="indefinite" />
      <animate attributeName="y" values="62;62;65.4;62;62" keyTimes="0;0.82;0.87;0.92;1" dur="3.4s" repeatCount="indefinite" />
    </rect>
    <rect x="426.5" y="62" width="5.5" height="8" rx="2.75" fill="{INK}">
      <animate attributeName="height" values="8;8;1.2;8;8" keyTimes="0;0.82;0.87;0.92;1" dur="3.4s" repeatCount="indefinite" />
      <animate attributeName="y" values="62;62;65.4;62;62" keyTimes="0;0.82;0.87;0.92;1" dur="3.4s" repeatCount="indefinite" />
    </rect>
  </g>

  <g filter="url(#pod-sh)">
    <rect x="312" y="72" width="216" height="142" rx="18" fill="{COBALT_SOFT}" stroke="{COBALT}" stroke-width="2" />
  </g>
  <!-- Little Paws Gripping Top Edge of Hero Pod -->
  <rect x="387" y="69" width="13" height="9" rx="4.5" fill="{WHITE}" stroke="{COBALT}" stroke-width="1.5" />
  <rect x="440" y="69" width="13" height="9" rx="4.5" fill="{WHITE}" stroke="{COBALT}" stroke-width="1.5" />

  <!-- Animated Spinning Gear + Pulsing Spring Leaf -->
  <g transform="translate(392, 108)">
    <g>
      <animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="7s" repeatCount="indefinite" />
      <circle cx="0" cy="0" r="11" fill="{WHITE}" stroke="{COBALT_DEEP}" stroke-width="2.2" />
      <circle cx="0" cy="0" r="4.2" fill="{COBALT_SOFT}" stroke="{COBALT_DEEP}" stroke-width="1.6" />
      <line x1="0" y1="-15" x2="0" y2="-11" stroke="{COBALT_DEEP}" stroke-width="3" stroke-linecap="round" />
      <line x1="0" y1="11" x2="0" y2="15" stroke="{COBALT_DEEP}" stroke-width="3" stroke-linecap="round" />
      <line x1="-15" y1="0" x2="-11" y2="0" stroke="{COBALT_DEEP}" stroke-width="3" stroke-linecap="round" />
      <line x1="11" y1="0" x2="15" y2="0" stroke="{COBALT_DEEP}" stroke-width="3" stroke-linecap="round" />
      <line x1="-10.5" y1="-10.5" x2="-7.8" y2="-7.8" stroke="{COBALT_DEEP}" stroke-width="2.6" stroke-linecap="round" />
      <line x1="7.8" y1="7.8" x2="10.5" y2="10.5" stroke="{COBALT_DEEP}" stroke-width="2.6" stroke-linecap="round" />
      <line x1="10.5" y1="-10.5" x2="7.8" y2="-7.8" stroke="{COBALT_DEEP}" stroke-width="2.6" stroke-linecap="round" />
      <line x1="-7.8" y1="7.8" x2="-10.5" y2="10.5" stroke="{COBALT_DEEP}" stroke-width="2.6" stroke-linecap="round" />
    </g>
  </g>
  <g transform="translate(448, 108)">
    <g>
      <animateTransform attributeName="transform" type="scale" values="1;1.14;1" dur="2.2s" repeatCount="indefinite" />
      <path d="M-10 8 C-10 -6 2 -14 14 -12 C12 2 2 14 -10 8 Z" fill="{MINT}" stroke="{MINT_DEEP}" stroke-width="1.3" />
      <path d="M-8 6 Q2 -2 10 -8" fill="none" stroke="{WHITE}" stroke-width="1.5" stroke-linecap="round" />
    </g>
  </g>
  <text x="420" y="144" text-anchor="middle" font-family="{SANS}" font-size="15.5" font-weight="800" fill="{INK}">Java &amp; Spring Core</text>
{core_pills_1}
{core_pills_2}

  <!-- ================= STATION 3: DATA & DELIVERY VAULT ================= -->
  <g filter="url(#pod-sh)">
    <rect x="596" y="76" width="210" height="136" rx="18" fill="{MINT_SOFT}" stroke="#A7F3D0" stroke-width="1.4" />
  </g>
  <!-- Sleek 3-Layer Database Cylinder with Breathing Emerald LEDs -->
  <g transform="translate(701, 105)">
    <path d="M-30 12 V20 C-30 25 30 25 30 20 V12" fill="{WHITE}" stroke="{MINT_DEEP}" stroke-width="1.4" />
    <path d="M-30 2 V10 C-30 15 30 15 30 10 V2" fill="{WHITE}" stroke="{MINT_DEEP}" stroke-width="1.4" />
    <path d="M-30 -8 V0 C-30 5 30 5 30 0 V-8" fill="{WHITE}" stroke="{MINT_DEEP}" stroke-width="1.4" />
    <ellipse cx="0" cy="-8" rx="30" ry="6.5" fill="#D1FAE5" stroke="{MINT_DEEP}" stroke-width="1.4" />
    <circle cx="-16" cy="2" r="2.2" fill="{MINT}">
      <animate attributeName="opacity" values="1;0.25;1" dur="1.6s" begin="0s" repeatCount="indefinite" />
    </circle>
    <circle cx="-16" cy="12" r="2.2" fill="{MINT}">
      <animate attributeName="opacity" values="1;0.25;1" dur="1.6s" begin="0.5s" repeatCount="indefinite" />
    </circle>
    <circle cx="-16" cy="22" r="2.2" fill="{MINT}">
      <animate attributeName="opacity" values="1;0.25;1" dur="1.6s" begin="1.0s" repeatCount="indefinite" />
    </circle>
  </g>
  <text x="701" y="146" text-anchor="middle" font-family="{SANS}" font-size="15.5" font-weight="800" fill="{INK}">Data &amp; Ship</text>
{db_pills_1}
{db_pills_2}

  <!-- Bottom Crisp Caption -->
  <text x="420" y="238" text-anchor="middle" font-family="{SANS}" font-size="12.5" font-weight="500" fill="{MUTED}">Clean OOP architecture, RESTful endpoints, relational data modeling &amp; automated testing.</text>
</svg>
"""


def render_project_card(
    cid: str,
    bg: str,
    border: str,
    accent: str,
    eyebrow: str,
    title: str,
    line1: str,
    line2: str,
    pills: list[str],
    diorama_svg: str,
    show_arrow: bool = False,
) -> str:
    pill_nodes = []
    px = 24
    for p in pills:
        w = max(50, int(len(p) * 6.4 + 20))
        pill_nodes.append(
            f'  <rect x="{px}" y="185" width="{w}" height="25" rx="12.5" fill="{WHITE}" stroke="{border}" stroke-width="1.1" />\n'
            f'  <text x="{px + w / 2.0:.1f}" y="201" text-anchor="middle" font-family="{MONO}" font-size="10.4" font-weight="700" fill="{INK}">{escape(p)}</text>'
        )
        px += w + 7
    pills_markup = "\n".join(pill_nodes)

    arrow = ""
    if show_arrow:
        arrow = (
            f'  <g stroke="{accent}" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" fill="none">\n'
            f'    <line x1="378" y1="30" x2="387" y2="21" />\n'
            f'    <polyline points="380,21 387,21 387,28" />\n'
            f'  </g>'
        )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="412" height="235" viewBox="0 0 412 235" role="img" aria-label="{escape(title)}">
  <defs>
    <clipPath id="sc-clip-{cid}">
      <rect x="0.75" y="0.75" width="410.5" height="233.5" rx="20" />
    </clipPath>
    <filter id="sc-sh-{cid}" x="-20%" y="-20%" width="140%" height="150%">
      <feDropShadow dx="0" dy="8" stdDeviation="8" flood-color="#1C1917" flood-opacity="0.10" />
    </filter>
  </defs>

  <g clip-path="url(#sc-clip-{cid})">
    <rect x="0" y="0" width="412" height="235" fill="{bg}" />
  </g>
  <rect x="0.75" y="0.75" width="410.5" height="233.5" rx="20" fill="none" stroke="{border}" stroke-width="1.5" />

  <text x="24" y="34" font-family="{MONO}" font-size="10.4" font-weight="700" letter-spacing="1.0" fill="{accent}">{escape(eyebrow)}</text>
{arrow}

  <text x="24" y="66" font-family="{SANS}" font-size="21.5" font-weight="800" letter-spacing="-0.4" fill="{INK}">{escape(title)}</text>

  <text x="24" y="96" font-family="{SANS}" font-size="13.5" font-weight="400" fill="{SLATE}">{escape(line1)}</text>
  <text x="24" y="116" font-family="{SANS}" font-size="13.5" font-weight="400" fill="{SLATE}">{escape(line2)}</text>

{pills_markup}

  <!-- Right-Side Animated Mini Diorama -->
{diorama_svg}
</svg>
"""


def build_project_scenes() -> dict[str, str]:
    # 1. Pixloo — Mini phone + glowing sunset Polaroid + expanding liquid ripples + sparkle
    pixloo_art = f"""  <g transform="translate(290, 48)" filter="url(#sc-sh-pixloo)">
    <rect x="0" y="0" width="88" height="150" rx="20" fill="{WHITE}" stroke="#F3C9BA" stroke-width="1.6" />
    <rect x="6" y="6" width="76" height="138" rx="15" fill="{PORCELAIN}" />
    <rect x="31" y="12" width="26" height="3.2" rx="1.6" fill="#E6D5CC" />
    <!-- Polaroid print -->
    <rect x="14" y="36" width="60" height="72" rx="9" fill="{WHITE}" stroke="#F1DDD4" stroke-width="1" />
    <rect x="18" y="40" width="52" height="52" rx="6" fill="{CORAL}" />
    <circle cx="54" cy="56" r="7.5" fill="#FFF3E5" opacity="0.92" />
    <path d="M18 76 Q33 63 46 73 T70 70 L70 86 Q70 92 64 92 L24 92 Q18 92 18 86 Z" fill="#9E311D" opacity="0.45" />
    <!-- Expanding Liquid-Glass Ripples -->
    <circle cx="44" cy="66" r="10" fill="none" stroke="{WHITE}" stroke-width="1.8">
      <animate attributeName="r" values="6;25" dur="2.2s" begin="0s" repeatCount="indefinite" />
      <animate attributeName="opacity" values="0.95;0" dur="2.2s" begin="0s" repeatCount="indefinite" />
    </circle>
    <circle cx="44" cy="66" r="10" fill="none" stroke="{WHITE}" stroke-width="1.5">
      <animate attributeName="r" values="6;25" dur="2.2s" begin="1.1s" repeatCount="indefinite" />
      <animate attributeName="opacity" values="0.9;0" dur="2.2s" begin="1.1s" repeatCount="indefinite" />
    </circle>
    <circle cx="44" cy="66" r="2.8" fill="{WHITE}" />
    <rect x="28" y="122" width="32" height="3.5" rx="1.75" fill="#E6D5CC" />
  </g>
  <!-- Twinkling Coral Sparkle -->
  <g transform="translate(382, 54)">
    <path d="M0 -10 Q2 -2 10 0 Q2 2 0 10 Q-2 2 -10 0 Q-2 -2 0 -10 Z" fill="{CORAL}">
      <animateTransform attributeName="transform" type="scale" values="0.7;1.18;0.7" dur="2.1s" repeatCount="indefinite" />
    </path>
  </g>"""

    # 2. Packture International — Levitating 3D box cycling 3 brand colors synced with swatch dots
    packture_art = f"""  <ellipse cx="332" cy="158" rx="38" ry="7" fill="{COBALT_DEEP}" opacity="0.12">
    <animate attributeName="rx" values="38;31;38" dur="3.6s" repeatCount="indefinite" />
  </ellipse>
  <g>
    <animateTransform attributeName="transform" type="translate" values="0 0; 0 -7; 0 0" dur="3.6s" repeatCount="indefinite" />
    <g transform="translate(332, 102)" filter="url(#sc-sh-packture)">
      <!-- Top Face -->
      <polygon points="0,-38 44,-16 0,6 -44,-16" fill="{WHITE}" stroke="{COBALT_DEEP}" stroke-width="1.4" stroke-linejoin="round" />
      <polygon points="-22,-27 22,-5 12,0 -32,-22" fill="#E2E8F0" opacity="0.78" />
      <!-- Left Face (Cycles Cobalt -> Coral -> Mint) -->
      <polygon points="-44,-16 0,6 0,48 -44,26" stroke="{INK}" stroke-opacity="0.22" stroke-width="1.2" stroke-linejoin="round">
        <animate attributeName="fill" values="#BFDBFE;#FECACA;#A7F3D0;#BFDBFE" dur="6s" repeatCount="indefinite" />
      </polygon>
      <!-- Right Face (Darker shade synced) -->
      <polygon points="44,-16 0,6 0,48 44,26" stroke="{INK}" stroke-opacity="0.22" stroke-width="1.2" stroke-linejoin="round">
        <animate attributeName="fill" values="#60A5FA;#F87171;#34D399;#60A5FA" dur="6s" repeatCount="indefinite" />
      </polygon>
      <polygon points="-32,-1 -11,10 -11,22 -32,11" fill="{WHITE}" opacity="0.86" />
    </g>
  </g>
  <!-- 3 Synced Pulsing Swatch Dots -->
  <rect x="294" y="175" width="76" height="26" rx="13" fill="{WHITE}" stroke="#C9DFFB" stroke-width="1.1" />
  <circle cx="312" cy="188" r="5" fill="{COBALT}">
    <animate attributeName="r" values="6.5;4.5;4.5;6.5" keyTimes="0;0.33;0.66;1" dur="6s" repeatCount="indefinite" />
  </circle>
  <circle cx="332" cy="188" r="5" fill="{CORAL}">
    <animate attributeName="r" values="4.5;6.5;4.5;4.5" keyTimes="0;0.33;0.66;1" dur="6s" repeatCount="indefinite" />
  </circle>
  <circle cx="352" cy="188" r="5" fill="{MINT}">
    <animate attributeName="r" values="4.5;4.5;6.5;4.5" keyTimes="0;0.33;0.66;1" dur="6s" repeatCount="indefinite" />
  </circle>"""

    # 3. Kalai Tiles Gallery — Tilting marble slab + 8 golden particles detaching upward
    particles = [
        (24, -18, 6, "-0.5s", "2.6s", HONEY),
        (36, -10, 5, "-1.2s", "2.4s", HONEY_DEEP),
        (16, -28, 4.5, "-1.9s", "2.8s", "#FBBF24"),
        (44, -22, 5.5, "-0.9s", "2.5s", HONEY),
        (28, -4, 4, "-1.6s", "2.7s", "#FDE047"),
        (10, -20, 4.5, "-2.1s", "2.3s", HONEY_DEEP),
        (40, -32, 3.8, "-0.2s", "2.6s", HONEY),
        (32, -38, 4.8, "-1.4s", "3.0s", "#FBBF24"),
    ]
    p_svg = []
    for px, py, sz, begin, dur, col in particles:
        p_svg.append(
            f'    <rect x="{px}" y="{py}" width="{sz}" height="{sz}" rx="1.2" fill="{col}" opacity="0">\n'
            f'      <animate attributeName="opacity" values="0;0.95;0" dur="{dur}" begin="{begin}" repeatCount="indefinite" />\n'
            f'      <animateTransform attributeName="transform" type="translate" values="0 0; 12 -34" dur="{dur}" begin="{begin}" repeatCount="indefinite" />\n'
            f'    </rect>'
        )

    kalai_art = f"""  <ellipse cx="332" cy="184" rx="44" ry="8" fill="{HONEY_DEEP}" opacity="0.14" />
  <g transform="translate(332, 128)">
    <g filter="url(#sc-sh-kalai)">
      <animateTransform attributeName="transform" type="rotate" values="-4;4;-4" dur="4.6s" repeatCount="indefinite" />
      <!-- Marble Slab Side Bevel -->
      <polygon points="-44,-22 8,-44 48,-12 48,-2 -4,28 -44,-12" fill="#E3CE9E" />
      <polygon points="-44,-22 -4,18 -4,28 -44,-12" fill="#CEB47E" />
      <polygon points="-4,18 48,-12 48,-2 -4,28" fill="#ECD9AE" />
      <!-- Top Glossy Marble Face -->
      <polygon points="-44,-22 8,-44 48,-12 -4,18" fill="{WHITE}" stroke="{HONEY}" stroke-width="1.3" stroke-linejoin="round" />
      <path d="M-24 -18 Q-4 -26 12 -10 T34 -16" fill="none" stroke="{HONEY_DEEP}" stroke-width="1.4" opacity="0.58" stroke-linecap="round" />
      <path d="M-12 -32 Q6 -20 -4 -4" fill="none" stroke="{HONEY}" stroke-width="1.1" opacity="0.48" stroke-linecap="round" />
    </g>
    <!-- 8 Floating Dissolve Particles -->
{chr(10).join(p_svg)}
  </g>"""

    # 4. Spring Boot CRUD Suite — Gear node <-> MySQL cylinder + bouncing packets + 200 OK pulse
    spring_art = f"""  <defs>
    <path id="sp-req" d="M300 100 L356 100" />
    <path id="sp-res" d="M356 120 L300 120" />
  </defs>
  <!-- Pulsing 200 OK Badge -->
  <rect x="292" y="54" width="76" height="24" rx="12" fill="{WHITE}" stroke="{MINT}" stroke-width="1.2">
    <animate attributeName="opacity" values="0.72;1;0.72" dur="2.0s" repeatCount="indefinite" />
  </rect>
  <circle cx="308" cy="66" r="3.2" fill="{MINT}" />
  <text x="336" y="70" text-anchor="middle" font-family="{MONO}" font-size="10.2" font-weight="700" fill="{MINT_DEEP}">200 OK</text>

  <!-- Track lines -->
  <line x1="300" y1="100" x2="356" y2="100" stroke="#A7F3D0" stroke-width="2" stroke-dasharray="4 4" />
  <line x1="300" y1="120" x2="356" y2="120" stroke="#A7F3D0" stroke-width="2" stroke-dasharray="4 4" />

  <!-- Bouncing Request & Response Packets -->
  <circle r="4.5" fill="{MINT_DEEP}" stroke="{WHITE}" stroke-width="1.4">
    <animateMotion dur="1.5s" begin="-0.35s" repeatCount="indefinite"><mpath href="#sp-req" /></animateMotion>
  </circle>
  <circle r="4.5" fill="{COBALT}" stroke="{WHITE}" stroke-width="1.4">
    <animateMotion dur="1.5s" begin="-1.05s" repeatCount="indefinite"><mpath href="#sp-res" /></animateMotion>
  </circle>

  <!-- Spring Gear Node -->
  <g transform="translate(284, 110)" filter="url(#sc-sh-spring)">
    <circle cx="0" cy="0" r="22" fill="{WHITE}" stroke="{MINT}" stroke-width="1.6" />
    <g>
      <animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="6s" repeatCount="indefinite" />
      <circle cx="0" cy="0" r="8" fill="{MINT_SOFT}" stroke="{MINT_DEEP}" stroke-width="2" />
      <line x1="0" y1="-12" x2="0" y2="-8.5" stroke="{MINT_DEEP}" stroke-width="2.4" stroke-linecap="round" />
      <line x1="0" y1="8.5" x2="0" y2="12" stroke="{MINT_DEEP}" stroke-width="2.4" stroke-linecap="round" />
      <line x1="-12" y1="0" x2="-8.5" y2="0" stroke="{MINT_DEEP}" stroke-width="2.4" stroke-linecap="round" />
      <line x1="8.5" y1="0" x2="12" y2="0" stroke="{MINT_DEEP}" stroke-width="2.4" stroke-linecap="round" />
    </g>
  </g>

  <!-- MySQL Cylinder -->
  <g transform="translate(366, 110)" filter="url(#sc-sh-spring)">
    <path d="M-24 10 V18 C-24 22 24 22 24 18 V10" fill="{WHITE}" stroke="{MINT_DEEP}" stroke-width="1.5" />
    <path d="M-24 0 V8 C-24 12 24 12 24 8 V0" fill="{WHITE}" stroke="{MINT_DEEP}" stroke-width="1.5" />
    <path d="M-24 -10 V-2 C-24 2 24 2 24 -2 V-10" fill="{WHITE}" stroke="{MINT_DEEP}" stroke-width="1.5" />
    <ellipse cx="0" cy="-10" rx="24" ry="6" fill="#D1FAE5" stroke="{MINT_DEEP}" stroke-width="1.5" />
  </g>

  <text x="328" y="168" text-anchor="middle" font-family="{MONO}" font-size="10.2" font-weight="700" fill="{MINT_DEEP}">REST &#x2194; JPA &#x2194; SQL</text>"""

    return {
        "scene-pixloo.svg": render_project_card(
            "pixloo",
            CORAL_SOFT,
            "#F7D2C5",
            CORAL_DEEP,
            "ANDROID · GPU SHADERS",
            "Pixloo",
            "Live wallpaper studio with",
            "6 AGSL shaders & 60 FPS intro.",
            ["Kotlin", "Compose", "AGSL"],
            pixloo_art,
            show_arrow=True,
        ),
        "scene-packture.svg": render_project_card(
            "packture",
            "#F0F7FF",
            "#C8DFF9",
            COBALT_DEEP,
            "CLIENT 3D WEB APP",
            "Packture Int'l",
            "B2B product catalog with live",
            "3D variants & smart filtering.",
            ["React", "3D Model", "UI/UX"],
            packture_art,
            show_arrow=True,
        ),
        "scene-kalai.svg": render_project_card(
            "kalai",
            HONEY_SOFT,
            "#F5DFB3",
            HONEY_DEEP,
            "3D WEBGL SHOWROOM",
            "Kalai Tiles",
            "Luxury showroom with particle-",
            "dissolve 3D marble & shaders.",
            ["Three.js", "WebGL", "GSAP"],
            kalai_art,
            show_arrow=False,
        ),
        "scene-spring.svg": render_project_card(
            "spring",
            "#EFFBF6",
            "#BEEED8",
            MINT_DEEP,
            "JAVA FULL-STACK",
            "Spring CRUD Suite",
            "RESTful platform with Spring",
            "Boot, JPA/Hibernate & MySQL.",
            ["Java", "Spring", "MySQL"],
            spring_art,
            show_arrow=False,
        ),
    }


def render_vibe_portal_divider() -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="840" height="56" viewBox="0 0 840 56" role="img" aria-label="Meanwhile in the Lab — Vibe Coding &amp; Creative Playground">
  <path d="M0 28 Q70 20 140 28 T280 28 T420 28 T560 28 T700 28 T840 28" fill="none" stroke="#DDD6FE" stroke-width="1.8" />

  <!-- Centered Lavender-Coral Pill -->
  <rect x="172" y="10" width="548" height="36" rx="18" fill="#F5F3FF" stroke="#C4B5FD" stroke-width="1.3" />
  <text x="446" y="32" text-anchor="middle" font-family="{MONO}" font-size="11.2" font-weight="700" letter-spacing="0.8" fill="{IRIS_DEEP}">&#x2726;  MEANWHILE IN THE LAB  &#x2014;  VIBE CODING &amp; CREATIVE PLAYGROUND  &#x2726;</text>

  <!-- Cute Winged Matte-White Orb Buddy Bobbing Beside Pill -->
  <g transform="translate(132, 28)">
    <g>
      <animateTransform attributeName="transform" type="translate" values="0 -4; 0 4; 0 -4" dur="2.6s" repeatCount="indefinite" />
      <!-- Flapping Tiny Wings -->
      <path d="M-13 0 Q-24 -10 -20 4 Q-16 8 -11 2 Z" fill="{WHITE}" stroke="{IRIS}" stroke-width="1.2">
        <animateTransform attributeName="transform" type="rotate" values="-12 -13 0; 14 -13 0; -12 -13 0" dur="0.9s" repeatCount="indefinite" />
      </path>
      <path d="M13 0 Q24 -10 20 4 Q16 8 11 2 Z" fill="{WHITE}" stroke="{IRIS}" stroke-width="1.2">
        <animateTransform attributeName="transform" type="rotate" values="12 13 0; -14 13 0; 12 13 0" dur="0.9s" repeatCount="indefinite" />
      </path>
      <circle cx="0" cy="0" r="14" fill="{WHITE}" stroke="#C4B5FD" stroke-width="1.4" />
      <rect x="-6.5" y="-3" width="3.5" height="6" rx="1.75" fill="{INK}" />
      <rect x="3" y="-3" width="3.5" height="6" rx="1.75" fill="{INK}" />
      <circle cx="-8.5" cy="4" r="2" fill="#FECACA" opacity="0.8" />
      <circle cx="8.5" cy="4" r="2" fill="#FECACA" opacity="0.8" />
    </g>
  </g>
</svg>
"""


def render_vibe_coding_playground() -> str:
    cards = [
        (
            27,
            IRIS,
            "Vibe Coding",
            "Antigravity & rapid",
            "prompt-to-code loops.",
            # Pulsing Bolt Icon
            f'<path d="M13 3 L5.5 12 H11.5 L10 20 L18.5 10.5 H12.5 Z" fill="{IRIS}" fill-opacity="0.20" stroke="{IRIS}" stroke-width="1.6" stroke-linejoin="round">'
            f'<animate attributeName="opacity" values="0.65;1;0.65" dur="1.8s" repeatCount="indefinite" /></path>',
        ),
        (
            227,
            COBALT,
            "Liquid Shaders",
            "WebGL liquid glass,",
            "glints & AGSL ripples.",
            # Animated Wave Icon
            f'<path d="M2 13 Q7 6 12 13 T22 13" fill="none" stroke="{COBALT}" stroke-width="2" stroke-linecap="round">'
            f'<animate attributeName="d" values="M2 13 Q7 6 12 13 T22 13; M2 13 Q7 20 12 13 T22 13; M2 13 Q7 6 12 13 T22 13" dur="2.6s" repeatCount="indefinite" /></path>',
        ),
        (
            427,
            CORAL,
            "3D & Brand Motion",
            "Cinema 4D intros &",
            "calligraphy reveals.",
            # Orbiting Ring Icon (crisp tilted orbit + revolving planet dot)
            f'<circle cx="12" cy="12" r="4.5" fill="{CORAL}" fill-opacity="0.22" stroke="{CORAL}" stroke-width="1.6" />'
            f'<g transform="rotate(-24 12 12)">'
            f'<ellipse id="mini-orbit" cx="12" cy="12" rx="10.5" ry="4.5" fill="none" stroke="{CORAL}" stroke-width="1.25" stroke-dasharray="3.5 2.5" />'
            f'<circle r="2.2" fill="{CORAL}">'
            f'<animateMotion dur="2.6s" begin="-0.6s" repeatCount="indefinite" path="M1.5 12 A10.5 4.5 0 1 1 22.5 12 A10.5 4.5 0 1 1 1.5 12 Z" />'
            f'</circle></g>',
        ),
        (
            627,
            MINT,
            "Tactile Micro-UI",
            "Vernier dials, 60 FPS",
            "Lottie & clean craft.",
            # Gliding Dial Icon
            f'<line x1="2" y1="12" x2="22" y2="12" stroke="#A7F3D0" stroke-width="3" stroke-linecap="round" />'
            f'<circle cx="12" cy="12" r="5" fill="{WHITE}" stroke="{MINT}" stroke-width="2">'
            f'<animate attributeName="cx" values="7;17;7" dur="2.8s" repeatCount="indefinite" /></circle>',
        ),
    ]

    tiles_svg = []
    for x, accent, title, l1, l2, icon in cards:
        tiles_svg.append(
            f'  <g filter="url(#lab-sh)">\n'
            f'    <rect x="{x}" y="186" width="186" height="106" rx="16" fill="{WHITE}" fill-opacity="0.94" stroke="{accent}" stroke-opacity="0.32" stroke-width="1.2" />\n'
            f'  </g>\n'
            f'  <g transform="translate({x + 15}, 198)">{icon}</g>\n'
            f'  <text x="{x + 16}" y="242" font-family="{SANS}" font-size="14.5" font-weight="700" fill="{INK}">{escape(title)}</text>\n'
            f'  <text x="{x + 16}" y="263" font-family="{SANS}" font-size="12.2" fill="{SLATE}">{escape(l1)}</text>\n'
            f'  <text x="{x + 16}" y="280" font-family="{SANS}" font-size="12.2" fill="{SLATE}">{escape(l2)}</text>'
        )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="840" height="320" viewBox="0 0 840 320" role="img" aria-label="Vibe Coding &amp; Creative R&amp;D Playground">
  <defs>
    <clipPath id="vp-clip">
      <rect x="0.75" y="0.75" width="838.5" height="318.5" rx="24" />
    </clipPath>
    <clipPath id="glass-btn-clip">
      <rect x="652" y="106" width="136" height="44" rx="22" />
    </clipPath>
    <linearGradient id="vp-bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#F5F3FF" />
      <stop offset="52%" stop-color="#FFF5F0" />
      <stop offset="100%" stop-color="#F0FDFA" />
    </linearGradient>
    <linearGradient id="glass-btn-fill" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0.96" />
      <stop offset="55%" stop-color="#DBEAFE" stop-opacity="0.75" />
      <stop offset="100%" stop-color="#EDE9FE" stop-opacity="0.82" />
    </linearGradient>
    <path id="spark-path" d="M750 78 Q742 94 726 108" />
    <filter id="lab-sh" x="-12%" y="-15%" width="124%" height="140%">
      <feDropShadow dx="0" dy="6" stdDeviation="8" flood-color="#4C1D95" flood-opacity="0.08" />
    </filter>
    <style>
      @keyframes caretVP {{
        0%, 49% {{ opacity: 1; }}
        50%, 100% {{ opacity: 0; }}
      }}
      .vp-caret {{ animation: caretVP 1.0s steps(1, end) infinite; }}
    </style>
  </defs>

  <g clip-path="url(#vp-clip)">
    <rect x="0" y="0" width="840" height="320" fill="url(#vp-bg)" />
    <!-- Drifting Pastel Aurora Circles -->
    <circle cx="130" cy="70" r="110" fill="#DDD6FE" opacity="0.34">
      <animate attributeName="cx" values="130;175;130" dur="9s" repeatCount="indefinite" />
    </circle>
    <circle cx="720" cy="95" r="120" fill="#FECDD3" opacity="0.28">
      <animate attributeName="cy" values="95;130;95" dur="10s" repeatCount="indefinite" />
    </circle>
    <circle cx="480" cy="285" r="110" fill="#A7F3D0" opacity="0.26">
      <animate attributeName="cx" values="480;535;480" dur="11s" repeatCount="indefinite" />
    </circle>
  </g>
  <rect x="0.75" y="0.75" width="838.5" height="318.5" rx="24" fill="none" stroke="#DDD6FE" stroke-width="1.5" />

  <!-- Top Left Editorial Copy -->
  <rect x="34" y="28" width="290" height="26" rx="13" fill="#EDE9FE" stroke="#C4B5FD" stroke-width="1" />
  <text x="179" y="44.8" text-anchor="middle" font-family="{MONO}" font-size="10.2" font-weight="700" letter-spacing="0.7" fill="{IRIS_DEEP}">SEPARATE MODE  &#x2022;  AI-NATIVE PROTOTYPING</text>

  <text x="34" y="92" font-family="{SANS}" font-size="28" font-weight="800" letter-spacing="-0.7" fill="{INK}">Vibe Coding &amp; Creative R&amp;D</text>
  <text x="34" y="124" font-family="{SANS}" font-size="14" font-weight="400" fill="{SLATE}">Beyond structured Java backends, I pair AI workflows with shaders &amp;</text>
  <text x="34" y="146" font-family="{SANS}" font-size="14" font-weight="400" fill="{SLATE}">3D motion to turn wild visual ideas into living prototypes fast.</text>

  <!-- Top Right Animated "Prompt -> Magic" Mascot Scene -->
  <!-- Floating Prompt Bar -->
  <g filter="url(#lab-sh)">
    <rect x="498" y="34" width="212" height="40" rx="20" fill="{WHITE}" stroke="#C4B5FD" stroke-width="1.3" />
    <circle cx="518" cy="54" r="6" fill="#EDE9FE" />
    <text x="518" y="57.5" text-anchor="middle" font-family="{SANS}" font-size="9" font-weight="700" fill="{IRIS_DEEP}">&#x2726;</text>
    <text x="531" y="58" font-family="{MONO}" font-size="11.2" font-weight="600" fill="{INK}">make it glow &amp; move<tspan class="vp-caret" fill="{IRIS}">|</tspan></text>
  </g>

  <!-- Subtle Dashed Prompt -> Mascot Flow -->
  <path d="M710 54 Q725 52 738 54" fill="none" stroke="#C4B5FD" stroke-width="1.6" stroke-dasharray="3 3" stroke-linecap="round" />

  <!-- Rainbow-Pastel Spark Stream shot from Mascot into Liquid-Glass Button -->
  <circle r="3.8" fill="{CORAL}">
    <animateMotion dur="1.6s" begin="-0.2s" repeatCount="indefinite"><mpath href="#spark-path" /></animateMotion>
  </circle>
  <circle r="3.6" fill="{COBALT}">
    <animateMotion dur="1.6s" begin="-0.6s" repeatCount="indefinite"><mpath href="#spark-path" /></animateMotion>
  </circle>
  <circle r="3.4" fill="{MINT}">
    <animateMotion dur="1.6s" begin="-1.0s" repeatCount="indefinite"><mpath href="#spark-path" /></animateMotion>
  </circle>
  <circle r="3.6" fill="{IRIS}">
    <animateMotion dur="1.6s" begin="-1.4s" repeatCount="indefinite"><mpath href="#spark-path" /></animateMotion>
  </circle>

  <!-- Cute Winged Matte-White Sphere Mascot with Rotating Sky-Blue Orbital Ring -->
  <g transform="translate(766, 56)">
    <g>
      <animateTransform attributeName="transform" type="translate" values="0 -4; 0 4; 0 -4" dur="3.0s" repeatCount="indefinite" />
      <ellipse cx="0" cy="0" rx="34" ry="11" fill="none" stroke="{COBALT}" stroke-width="1.6" opacity="0.65">
        <animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="5.5s" repeatCount="indefinite" />
      </ellipse>
      <path d="M-20 0 Q-34 -12 -30 4 Q-24 10 -17 4 Z" fill="{WHITE}" stroke="#C4B5FD" stroke-width="1.2">
        <animateTransform attributeName="transform" type="rotate" values="-10 -20 0; 12 -20 0; -10 -20 0" dur="1.1s" repeatCount="indefinite" />
      </path>
      <path d="M20 0 Q34 -12 30 4 Q24 10 17 4 Z" fill="{WHITE}" stroke="#C4B5FD" stroke-width="1.2">
        <animateTransform attributeName="transform" type="rotate" values="10 20 0; -12 20 0; 10 20 0" dur="1.1s" repeatCount="indefinite" />
      </path>
      <circle cx="0" cy="0" r="22" fill="{WHITE}" stroke="#E2D9F3" stroke-width="1.5" filter="url(#lab-sh)" />
      <rect x="-9.5" y="-5" width="4.8" height="8.5" rx="2.4" fill="{INK}">
        <animate attributeName="height" values="8.5;8.5;1.2;8.5;8.5" keyTimes="0;0.84;0.88;0.92;1" dur="3.8s" repeatCount="indefinite" />
        <animate attributeName="y" values="-5;-5;-1.35;-5;-5" keyTimes="0;0.84;0.88;0.92;1" dur="3.8s" repeatCount="indefinite" />
      </rect>
      <rect x="4.7" y="-5" width="4.8" height="8.5" rx="2.4" fill="{INK}">
        <animate attributeName="height" values="8.5;8.5;1.2;8.5;8.5" keyTimes="0;0.84;0.88;0.92;1" dur="3.8s" repeatCount="indefinite" />
        <animate attributeName="y" values="-5;-5;-1.35;-5;-5" keyTimes="0;0.84;0.88;0.92;1" dur="3.8s" repeatCount="indefinite" />
      </rect>
      <circle cx="-12" cy="5.5" r="2.8" fill="#FECACA" opacity="0.72" />
      <circle cx="12" cy="5.5" r="2.8" fill="#FECACA" opacity="0.72" />
    </g>
  </g>

  <!-- Shimmering Liquid-Glass Pill Button with Sweeping Crystal Sheen -->
  <g filter="url(#lab-sh)">
    <rect x="652" y="106" width="136" height="44" rx="22" fill="url(#glass-btn-fill)" stroke="{WHITE}" stroke-width="2" />
    <rect x="652" y="106" width="136" height="44" rx="22" fill="none" stroke="{IRIS}" stroke-opacity="0.32" stroke-width="1.2" />
  </g>
  <g clip-path="url(#glass-btn-clip)">
    <g transform="translate(652, 106)">
      <rect x="-24" y="-10" width="22" height="64" fill="{WHITE}" opacity="0.72" transform="skewX(-22)">
        <animateTransform attributeName="transform" type="translate" values="-20 0; 170 0" dur="3.0s" begin="-1.1s" repeatCount="indefinite" additive="sum" />
      </rect>
    </g>
  </g>
  <text x="720" y="132" text-anchor="middle" font-family="{SANS}" font-size="13.5" font-weight="700" fill="{IRIS_DEEP}">Liquid Glass &#x2726;</text>

  <!-- Bottom 4 Equal Playground Cards -->
{chr(10).join(tiles_svg)}
</svg>
"""


def render_studio_outro() -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="840" height="114" viewBox="0 0 840 114" role="img" aria-label="Java backend discipline. Creative studio energy.">
  <defs>
    <clipPath id="outro-clip">
      <rect x="0.75" y="0.75" width="838.5" height="112.5" rx="20" />
    </clipPath>
    <filter id="outro-sh" x="-15%" y="-25%" width="130%" height="160%">
      <feDropShadow dx="0" dy="5" stdDeviation="6" flood-color="#F06449" flood-opacity="0.28" />
    </filter>
  </defs>

  <g clip-path="url(#outro-clip)">
    <rect x="0" y="0" width="840" height="114" fill="{PORCELAIN}" />

    <!-- Cute Studio Character Peeking Up from Bottom Edge + Waving Arm -->
    <g transform="translate(80, 114)">
      <!-- Smoothly Waving Little Coral Arm -->
      <g>
        <animateTransform attributeName="transform" type="rotate" values="-18 -26 -24; 18 -26 -24; -18 -26 -24" dur="1.6s" repeatCount="indefinite" />
        <rect x="-41" y="-58" width="16" height="36" rx="8" fill="{CORAL}" stroke="{CORAL_DEEP}" stroke-width="1.2" />
        <circle cx="-33" cy="-58" r="8.5" fill="{WHITE}" stroke="#E6DCD2" stroke-width="1.2" />
      </g>
      <!-- Coral Hoodie Shoulders -->
      <path d="M-36 0 C-36 -38 36 -38 36 0 Z" fill="{CORAL}" stroke="{CORAL_DEEP}" stroke-width="1.2" />
      <!-- Matte-White Rounded Head -->
      <rect x="-32" y="-82" width="64" height="54" rx="25" fill="{WHITE}" stroke="#E6DCD2" stroke-width="1.5" />
      <!-- Blinking Pill Eyes -->
      <rect x="-14" y="-60" width="6.5" height="10" rx="3.25" fill="{INK}">
        <animate attributeName="height" values="10;10;1.2;10;10" keyTimes="0;0.84;0.88;0.92;1" dur="3.5s" repeatCount="indefinite" />
        <animate attributeName="y" values="-60;-60;-55.6;-60;-60" keyTimes="0;0.84;0.88;0.92;1" dur="3.5s" repeatCount="indefinite" />
      </rect>
      <rect x="7.5" y="-60" width="6.5" height="10" rx="3.25" fill="{INK}">
        <animate attributeName="height" values="10;10;1.2;10;10" keyTimes="0;0.84;0.88;0.92;1" dur="3.5s" repeatCount="indefinite" />
        <animate attributeName="y" values="-60;-60;-55.6;-60;-60" keyTimes="0;0.84;0.88;0.92;1" dur="3.5s" repeatCount="indefinite" />
      </rect>
      <ellipse cx="-20" cy="-46" rx="5" ry="3" fill="#FECACA" opacity="0.72" />
      <ellipse cx="20" cy="-46" rx="5" ry="3" fill="#FECACA" opacity="0.72" />
      <path d="M-6 -44 Q0 -38 6 -44" fill="none" stroke="{INK}" stroke-width="2" stroke-linecap="round" />
    </g>
  </g>
  <rect x="0.75" y="0.75" width="838.5" height="112.5" rx="20" fill="none" stroke="{BORDER}" stroke-width="1.5" />

  <!-- Center-Left Copy -->
  <text x="148" y="51" font-family="{SANS}" font-size="18.5" font-weight="800" letter-spacing="-0.3" fill="{INK}">Java backend discipline. Creative studio energy.</text>
  <text x="148" y="75" font-family="{SANS}" font-size="13.8" font-weight="400" fill="{SLATE}">Always excited for Java Full-Stack roles &amp; ambitious interactive builds &#x2014; @Ganesh-17l</text>

  <!-- Right Pulsing Coral Pill -->
  <g filter="url(#outro-sh)">
    <rect x="688" y="38" width="122" height="38" rx="19" fill="{CORAL}">
      <animate attributeName="opacity" values="0.92;1;0.92" dur="2.2s" repeatCount="indefinite" />
    </rect>
    <text x="749" y="61.5" text-anchor="middle" font-family="{SANS}" font-size="13.5" font-weight="700" fill="{WHITE}">Let's Build &#x2726;</text>
  </g>
</svg>
"""


def validate_and_write(path: Path, svg: str) -> None:
    if "<script" in svg.lower():
        raise RuntimeError(f"Script tag disallowed in {path.name}")
    try:
        ET.fromstring(svg)
    except ET.ParseError as exc:
        raise RuntimeError(f"XML parse error in {path.name}: {exc}") from exc
    path.write_text(svg, encoding="utf-8")
    print(f"Validated & wrote {path.name} ({len(svg)} bytes)")


def main() -> None:
    root = Path(__file__).resolve().parent.parent
    assets = root / "assets"
    assets.mkdir(parents=True, exist_ok=True)

    outputs: dict[str, str] = {
        "hero-studio-scene.svg": render_hero_studio_scene(),
        "java-fullstack-machine.svg": render_java_fullstack_machine(),
        "vibe-portal-divider.svg": render_vibe_portal_divider(),
        "vibe-coding-playground.svg": render_vibe_coding_playground(),
        "studio-outro.svg": render_studio_outro(),
    }
    outputs.update(build_project_scenes())

    for name, svg in outputs.items():
        validate_and_write(assets / name, svg)


if __name__ == "__main__":
    main()
