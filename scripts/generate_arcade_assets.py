#!/usr/bin/env python3
"""
Generate Minimalist Studio Arcade SVG assets for Ganesh-17l's GitHub Profile
and validate every generated SVG against xml.etree.ElementTree.
"""

from __future__ import annotations

from pathlib import Path
from xml.sax.saxutils import escape
import xml.etree.ElementTree as ET

OBSIDIAN = "#0D1117"
CONSOLE_SLATE = "#161B22"
RAIL = "#262E3A"
MINT = "#00F5D4"
CORAL = "#FF6B4A"
GOLD = "#FFD166"
VIOLET = "#A78BFA"
INK = "#E6EDF3"
HUD_SLATE = "#8B949E"

SANS = "'Inter', 'SF Pro Display', -apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"
MONO = "'JetBrains Mono', 'SFMono-Regular', Consolas, 'Liberation Mono', Menlo, monospace"


def render_arcade_hero() -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="920" height="260" viewBox="0 0 920 260" role="img" aria-label="GANESH M — Java Full-Stack, Android Compose &amp; 3D WebGL">
  <defs>
    <clipPath id="cabinet-clip">
      <rect x="0.75" y="0.75" width="918.5" height="258.5" rx="18" />
    </clipPath>
    <pattern id="pixel-dots" width="18" height="18" patternUnits="userSpaceOnUse">
      <circle cx="9" cy="9" r="1.0" fill="{INK}" opacity="0.035" />
    </pattern>
    <linearGradient id="scanline-shimmer" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="{MINT}" stop-opacity="0" />
      <stop offset="50%" stop-color="{MINT}" stop-opacity="0.035" />
      <stop offset="100%" stop-color="{MINT}" stop-opacity="0" />
    </linearGradient>
    <radialGradient id="marquee-glow" cx="0.50" cy="0.48" r="0.55">
      <stop offset="0%" stop-color="{MINT}" stop-opacity="0.06" />
      <stop offset="100%" stop-color="{OBSIDIAN}" stop-opacity="0" />
    </radialGradient>
    <style>
      @keyframes statusPulse {{
        0% {{ transform: scale(1); opacity: 0.78; }}
        70% {{ transform: scale(2.2); opacity: 0; }}
        100% {{ transform: scale(2.2); opacity: 0; }}
      }}
      @keyframes scanDrift {{
        0% {{ transform: translateY(-48px); }}
        100% {{ transform: translateY(270px); }}
      }}
      @keyframes cursorBlink {{
        0%, 49% {{ opacity: 1; }}
        50%, 100% {{ opacity: 0; }}
      }}
      .hud-pulse-ring {{
        transform-box: fill-box;
        transform-origin: center;
        animation: statusPulse 2.4s cubic-bezier(0.22, 1, 0.36, 1) infinite;
      }}
      .scanline-bar {{
        animation: scanDrift 6.5s linear infinite;
      }}
      .blink-cursor {{
        animation: cursorBlink 1.1s steps(1, end) infinite;
      }}
    </style>
  </defs>

  <g clip-path="url(#cabinet-clip)">
    <rect x="0" y="0" width="920" height="260" fill="{OBSIDIAN}" />
    <rect x="0" y="0" width="920" height="260" fill="url(#marquee-glow)" />
    <rect x="0" y="0" width="920" height="260" fill="url(#pixel-dots)" />
    <rect class="scanline-bar" x="0" y="0" width="920" height="44" fill="url(#scanline-shimmer)" />
  </g>

  <!-- Outer Cabinet Bezel -->
  <rect x="0.75" y="0.75" width="918.5" height="258.5" rx="18" fill="none" stroke="{RAIL}" stroke-width="1.5" />

  <!-- Corner HUD Brackets (Mint & Coral) -->
  <g fill="none" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
    <path d="M16 34 L16 16 L34 16" stroke="{MINT}" opacity="0.82" />
    <path d="M886 16 L904 16 L904 34" stroke="{CORAL}" opacity="0.82" />
    <path d="M16 226 L16 244 L34 244" stroke="{CORAL}" opacity="0.82" />
    <path d="M886 244 L904 244 L904 226" stroke="{MINT}" opacity="0.82" />
  </g>

  <!-- Top-Left Console Indicator LEDs -->
  <circle cx="40" cy="34" r="4" fill="{CORAL}" />
  <circle cx="55" cy="34" r="4" fill="{GOLD}" />
  <circle cx="70" cy="34" r="4" fill="{MINT}" />
  <text x="86" y="37.5" font-family="{MONO}" font-size="10" font-weight="600" letter-spacing="1.4" fill="{HUD_SLATE}">ARCADE STUDIO // REV 2.2</text>

  <!-- Top-Right Live Status HUD -->
  <rect x="616" y="20" width="268" height="28" rx="14" fill="#102224" stroke="{MINT}" stroke-opacity="0.36" stroke-width="1" />
  <circle class="hud-pulse-ring" cx="634" cy="34" r="3.6" fill="{MINT}" />
  <circle cx="634" cy="34" r="3.6" fill="{MINT}" />
  <text x="647" y="37.5" font-family="{MONO}" font-size="10" font-weight="700" letter-spacing="0.9" fill="{MINT}">PLAYER 01 // AVAILABLE FOR HIRE</text>

  <!-- Bold Display Title with 2px Mint Drop-Offset -->
  <text x="462" y="127" text-anchor="middle" font-family="{SANS}" font-size="52" font-weight="900" letter-spacing="3.5" fill="{MINT}" opacity="0.92">GANESH M</text>
  <text x="460" y="125" text-anchor="middle" font-family="{SANS}" font-size="52" font-weight="900" letter-spacing="3.5" fill="{INK}">GANESH M</text>

  <!-- Clean Role Ribbon -->
  <text x="460" y="166" text-anchor="middle" font-family="{MONO}" font-size="12.5" font-weight="700" letter-spacing="1.6" fill="{INK}">JAVA FULL-STACK<tspan fill="{MINT}">  &#x2022;  </tspan>ANDROID COMPOSE<tspan fill="{CORAL}">  &#x2022;  </tspan>3D WEBGL &amp; SHADERS</text>

  <!-- Micro-HUD Line with Blinking Cursor -->
  <rect x="234" y="191" width="452" height="28" rx="7" fill="{CONSOLE_SLATE}" stroke="{RAIL}" stroke-width="1" />
  <text x="460" y="209" text-anchor="middle" font-family="{MONO}" font-size="11" font-weight="700" letter-spacing="1.3" fill="{GOLD}">SYS.READY &#x2014; CHENNAI / BENGALURU / COIMBATORE <tspan class="blink-cursor" fill="{MINT}">_</tspan></text>
</svg>
"""


def render_player_hud() -> str:
    cells = [
        ("CLASS", "Java Full-Stack Dev", MINT, False),
        ("DEGREE", "MCA (2025) · B.Sc CS", GOLD, False),
        ("SPECIALTY", "Spring Boot · 3D · GPU", CORAL, False),
        ("STATUS", "Open to Opportunities", MINT, True),
    ]
    cols = []
    for idx, (label, value, color, has_dot) in enumerate(cells):
        cx = idx * 230 + 115
        cols.append(
            f'  <text x="{cx}" y="42" text-anchor="middle" font-family="{MONO}" font-size="10.5" font-weight="700" letter-spacing="1.8" fill="{color}">{escape(label)}</text>'
        )
        if has_dot:
            cols.append(
                f'  <circle cx="{cx - 88}" cy="71" r="3.5" fill="{MINT}" />\n'
                f'  <text x="{cx + 6}" y="76" text-anchor="middle" font-family="{SANS}" font-size="15.5" font-weight="700" fill="{INK}">{escape(value)}</text>'
            )
        else:
            cols.append(
                f'  <text x="{cx}" y="76" text-anchor="middle" font-family="{SANS}" font-size="15.5" font-weight="700" fill="{INK}">{escape(value)}</text>'
            )
        if idx > 0:
            vx = idx * 230
            cols.append(f'  <line x1="{vx}" y1="22" x2="{vx}" y2="98" stroke="{RAIL}" stroke-width="1" />')

    inner = "\n".join(cols)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="920" height="120" viewBox="0 0 920 120" role="img" aria-label="Player Telemetry HUD">
  <defs>
    <clipPath id="hud-clip">
      <rect x="0.75" y="0.75" width="918.5" height="118.5" rx="14" />
    </clipPath>
    <linearGradient id="hud-rail" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{MINT}" stop-opacity="0.15" />
      <stop offset="50%" stop-color="{MINT}" stop-opacity="0.85" />
      <stop offset="100%" stop-color="{MINT}" stop-opacity="0.15" />
    </linearGradient>
  </defs>
  <g clip-path="url(#hud-clip)">
    <rect x="0" y="0" width="920" height="120" fill="{CONSOLE_SLATE}" />
    <rect x="0" y="0.5" width="920" height="2" fill="url(#hud-rail)" />
  </g>
  <rect x="0.75" y="0.75" width="918.5" height="118.5" rx="14" fill="none" stroke="{RAIL}" stroke-width="1.5" />
{inner}
</svg>
"""


def render_cartridge(
    cid: str,
    slot: str,
    accent: str,
    title: str,
    line1: str,
    line2: str,
    pills: list[str],
) -> str:
    pill_nodes = []
    cur_x = 22
    for pill in pills:
        width = max(62, int(len(pill) * 7.0 + 24))
        text_x = cur_x + width / 2.0
        pill_nodes.append(
            f'  <rect x="{cur_x}" y="124" width="{width}" height="24" rx="6" fill="{OBSIDIAN}" stroke="{RAIL}" stroke-width="1" />\n'
            f'  <text x="{text_x:.1f}" y="139.8" text-anchor="middle" font-family="{MONO}" font-size="10.5" font-weight="600" fill="{INK}">{escape(pill)}</text>'
        )
        cur_x += width + 8
    pills_markup = "\n".join(pill_nodes)

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="440" height="170" viewBox="0 0 440 170" role="img" aria-label="{escape(slot)} — {escape(title)}">
  <defs>
    <clipPath id="cart-clip-{cid}">
      <rect x="0.75" y="0.75" width="438.5" height="168.5" rx="14" />
    </clipPath>
    <style>
      @keyframes cartGlow-{cid} {{
        0%, 100% {{ opacity: 0.72; }}
        50% {{ opacity: 1.0; }}
      }}
      .cart-rail-{cid} {{
        animation: cartGlow-{cid} 3.6s ease-in-out infinite;
      }}
    </style>
  </defs>

  <g clip-path="url(#cart-clip-{cid})">
    <rect x="0" y="0" width="440" height="170" fill="{CONSOLE_SLATE}" />
    <!-- Top Cartridge Grip Ridges (Left-Centered Accent + Micro Hardware Grooves) -->
    <rect class="cart-rail-{cid}" x="22" y="0.5" width="84" height="3" rx="1" fill="{accent}" />
    <g fill="{RAIL}">
      <rect x="366" y="18" width="22" height="2" rx="1" />
      <rect x="366" y="23" width="22" height="2" rx="1" />
      <rect x="366" y="28" width="22" height="2" rx="1" />
    </g>
  </g>

  <rect x="0.75" y="0.75" width="438.5" height="168.5" rx="14" fill="none" stroke="{RAIL}" stroke-width="1.2" />

  <!-- Corner Slot Stamp -->
  <text x="22" y="29" font-family="{MONO}" font-size="10.5" font-weight="700" letter-spacing="1.4" fill="{accent}">{escape(slot)}</text>

  <!-- Launch Arrow -->
  <g stroke="{HUD_SLATE}" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" fill="none">
    <line x1="406" y1="29" x2="415" y2="20" />
    <polyline points="408,20 415,20 415,27" />
  </g>

  <!-- Cartridge Title -->
  <text x="22" y="56" font-family="{SANS}" font-size="16.5" font-weight="800" letter-spacing="0.4" fill="{INK}">{escape(title)}</text>

  <!-- 2-Line Architectural Summary -->
  <text x="22" y="81" font-family="{SANS}" font-size="12.2" font-weight="400" fill="{HUD_SLATE}">{escape(line1)}</text>
  <text x="22" y="99" font-family="{SANS}" font-size="12.2" font-weight="400" fill="{HUD_SLATE}">{escape(line2)}</text>

  <!-- 3 Micro-Tech Pills -->
{pills_markup}
</svg>
"""


def render_hud_divider() -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="920" height="20" viewBox="0 0 920 20" role="img" aria-label="HUD divider">
  <defs>
    <linearGradient id="rail-l" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{RAIL}" stop-opacity="0" />
      <stop offset="100%" stop-color="{RAIL}" stop-opacity="1" />
    </linearGradient>
    <linearGradient id="rail-r" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{RAIL}" stop-opacity="1" />
      <stop offset="100%" stop-color="{RAIL}" stop-opacity="0" />
    </linearGradient>
  </defs>
  <line x1="0" y1="10" x2="444" y2="10" stroke="url(#rail-l)" stroke-width="1.2" />
  <line x1="476" y1="10" x2="920" y2="10" stroke="url(#rail-r)" stroke-width="1.2" />
  <polygon points="460,3 467,10 460,17 453,10" fill="{OBSIDIAN}" stroke="{MINT}" stroke-width="1.4" />
  <rect x="458.2" y="8.2" width="3.6" height="3.6" fill="{CORAL}" />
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

    write_and_validate(assets / "arcade-hero.svg", render_arcade_hero())
    write_and_validate(assets / "player-hud.svg", render_player_hud())
    write_and_validate(assets / "hud-divider.svg", render_hud_divider())

    cartridges = [
        (
            "pixloo",
            "SLOT 01",
            CORAL,
            "PIXLOO",
            "GPU Live Wallpaper Studio with 6 AGSL shaders,",
            "30/60 FPS pacing & 90+ JVM unit tests.",
            ["Kotlin", "Compose", "AGSL"],
        ),
        (
            "kalai",
            "SLOT 02",
            MINT,
            "KALAI TILES GALLERY",
            "Luxury interactive 3D tile showcase with WebGL",
            "dissolve shaders & Lenis smooth scroll.",
            ["React", "Three.js", "GSAP"],
        ),
        (
            "packture",
            "SLOT 03",
            GOLD,
            "PACKTURE INTERNATIONAL",
            "Responsive client platform with live 3D",
            "color-switching product catalog & filtering.",
            ["React", "3D WebGL", "UI/UX"],
        ),
        (
            "spring",
            "SLOT 04",
            VIOLET,
            "SPRING FULL-STACK APP",
            "End-to-end RESTful CRUD backend built with",
            "Spring Data JPA, Hibernate, MySQL & React.",
            ["Java", "Spring Boot", "MySQL"],
        ),
    ]

    for cid, slot, accent, title, line1, line2, pills in cartridges:
        write_and_validate(
            assets / f"cartridge-{cid}.svg",
            render_cartridge(cid, slot, accent, title, line1, line2, pills),
        )


if __name__ == "__main__":
    main()
