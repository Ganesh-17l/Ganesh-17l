#!/usr/bin/env python3
"""
Generate dual-theme (Light & Dark) Swiss-Studio SVG assets for Ganesh-17l's GitHub profile
and validate every generated SVG against xml.etree.ElementTree.
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from xml.sax.saxutils import escape
import xml.etree.ElementTree as ET


@dataclass(frozen=True)
class ThemePalette:
    name: str
    canvas: str
    card: str
    pill_bg: str
    border: str
    ink: str
    muted: str
    accent: str
    emerald: str
    emerald_tint: str


LIGHT = ThemePalette(
    name="light",
    canvas="#FFFFFF",
    card="#F8FAFC",
    pill_bg="#FFFFFF",
    border="#E2E8F0",
    ink="#0F172A",
    muted="#475569",
    accent="#2563EB",
    emerald="#059669",
    emerald_tint="#ECFDF5",
)

DARK = ThemePalette(
    name="dark",
    canvas="#0D1117",
    card="#161B22",
    pill_bg="#0D1117",
    border="#30363D",
    ink="#F0F6FC",
    muted="#8B949E",
    accent="#38BDF8",
    emerald="#34D399",
    emerald_tint="#0F2922",
)

FONT_STACK = "'Inter', 'SF Pro Display', -apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"
MONO_STACK = "'JetBrains Mono', 'SFMono-Regular', Consolas, 'Liberation Mono', Menlo, monospace"


def render_hero_svg(t: ThemePalette) -> str:
    grid_lines = []
    for x in range(40, 920, 40):
        grid_lines.append(f'    <line x1="{x}" y1="0" x2="{x}" y2="230" />')
    for y in range(40, 230, 40):
        grid_lines.append(f'    <line x1="0" y1="{y}" x2="920" y2="{y}" />')
    grid_block = "\n".join(grid_lines)

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="920" height="230" viewBox="0 0 920 230" role="img" aria-label="Ganesh M — Java Full-Stack Developer">
  <defs>
    <clipPath id="hero-clip-{t.name}">
      <rect x="0.5" y="0.5" width="919" height="229" rx="16" />
    </clipPath>
    <radialGradient id="hero-glow-{t.name}" cx="0.88" cy="0.18" r="0.55">
      <stop offset="0%" stop-color="{t.accent}" stop-opacity="0.10" />
      <stop offset="100%" stop-color="{t.card}" stop-opacity="0" />
    </radialGradient>
    <linearGradient id="hero-topline-{t.name}" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{t.accent}" stop-opacity="0.70" />
      <stop offset="45%" stop-color="{t.accent}" stop-opacity="0.15" />
      <stop offset="100%" stop-color="{t.accent}" stop-opacity="0" />
    </linearGradient>
    <style>
      @keyframes statusPulse {{
        0% {{ transform: scale(1); opacity: 0.72; }}
        70% {{ transform: scale(2.1); opacity: 0; }}
        100% {{ transform: scale(2.1); opacity: 0; }}
      }}
      .pulse-ring-{t.name} {{
        transform-box: fill-box;
        transform-origin: center;
        animation: statusPulse 2.4s cubic-bezier(0.22, 1, 0.36, 1) infinite;
      }}
    </style>
  </defs>

  <g clip-path="url(#hero-clip-{t.name})">
    <rect x="0" y="0" width="920" height="230" fill="{t.card}" />
    <rect x="0" y="0" width="920" height="230" fill="url(#hero-glow-{t.name})" />
    <g stroke="{t.ink}" stroke-width="1" opacity="0.025">
{grid_block}
    </g>
    <rect x="24" y="0.5" width="440" height="1.5" fill="url(#hero-topline-{t.name})" />
  </g>

  <rect x="0.5" y="0.5" width="919" height="229" rx="16" fill="none" stroke="{t.border}" stroke-width="1" />

  <!-- Top-left micro eyebrow -->
  <text x="40" y="42" font-family="{MONO_STACK}" font-size="11" font-weight="600" letter-spacing="1.6" fill="{t.muted}">SOFTWARE ENGINEER  &#x2022;  TAMIL NADU, INDIA</text>

  <!-- Top-right live availability pill -->
  <rect x="626" y="23" width="254" height="28" rx="14" fill="{t.emerald_tint}" stroke="{t.emerald}" stroke-opacity="0.32" stroke-width="1" />
  <circle class="pulse-ring-{t.name}" cx="644" cy="37" r="3.5" fill="{t.emerald}" />
  <circle cx="644" cy="37" r="3.5" fill="{t.emerald}" />
  <text x="657" y="40.5" font-family="{MONO_STACK}" font-size="10" font-weight="700" letter-spacing="0.8" fill="{t.emerald}">OPEN TO JAVA FULL-STACK ROLES</text>

  <!-- Geometric Headline -->
  <text x="40" y="112" font-family="{FONT_STACK}" font-size="44" font-weight="800" letter-spacing="-1.2" fill="{t.ink}">Ganesh M</text>

  <!-- Crisp Role Subtitle -->
  <text x="40" y="149" font-family="{FONT_STACK}" font-size="17" font-weight="600" fill="{t.ink}">Java Full-Stack Developer<tspan fill="{t.muted}" font-weight="400">  &#x2014;  </tspan><tspan fill="{t.accent}" font-weight="600">Spring Boot &#x00B7; React &#x00B7; Kotlin &#x00B7; 3D WebGL</tspan></text>

  <!-- Engineering Motto -->
  <text x="40" y="187" font-family="{FONT_STACK}" font-size="14" font-weight="400" fill="{t.muted}">Engineering reliable backend systems and 60 FPS interactive web &amp; mobile interfaces.</text>
</svg>
"""


def render_project_card_svg(
    t: ThemePalette,
    card_id: str,
    eyebrow: str,
    title: str,
    line1: str,
    line2: str,
    pills: list[str],
) -> str:
    pill_nodes = []
    cur_x = 22
    for pill in pills:
        width = max(58, int(len(pill) * 6.9 + 24))
        text_x = cur_x + width / 2.0
        pill_nodes.append(
            f'  <rect x="{cur_x}" y="128" width="{width}" height="24" rx="6" fill="{t.pill_bg}" stroke="{t.border}" stroke-width="1" />\n'
            f'  <text x="{text_x:.1f}" y="143.8" text-anchor="middle" font-family="{MONO_STACK}" font-size="10.8" font-weight="600" fill="{t.ink}">{escape(pill)}</text>'
        )
        cur_x += width + 8
    pills_markup = "\n".join(pill_nodes)

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="440" height="175" viewBox="0 0 440 175" role="img" aria-label="{escape(title)}">
  <defs>
    <clipPath id="card-clip-{card_id}-{t.name}">
      <rect x="0.5" y="0.5" width="439" height="174" rx="14" />
    </clipPath>
    <linearGradient id="card-line-{card_id}-{t.name}" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{t.accent}" stop-opacity="0.75" />
      <stop offset="65%" stop-color="{t.accent}" stop-opacity="0.18" />
      <stop offset="100%" stop-color="{t.accent}" stop-opacity="0" />
    </linearGradient>
    <style>
      @keyframes arrowNudge {{
        0%, 100% {{ transform: translate(0px, 0px); opacity: 0.72; }}
        50% {{ transform: translate(1.5px, -1.5px); opacity: 1; }}
      }}
      .card-arrow-{card_id}-{t.name} {{
        animation: arrowNudge 3.2s ease-in-out infinite;
      }}
    </style>
  </defs>

  <g clip-path="url(#card-clip-{card_id}-{t.name})">
    <rect x="0" y="0" width="440" height="175" fill="{t.card}" />
    <rect x="16" y="0.5" width="240" height="1.5" fill="url(#card-line-{card_id}-{t.name})" />
  </g>

  <rect x="0.5" y="0.5" width="439" height="174" rx="14" fill="none" stroke="{t.border}" stroke-width="1" />

  <!-- Category Eyebrow -->
  <text x="22" y="30" font-family="{MONO_STACK}" font-size="10.5" font-weight="700" letter-spacing="1.2" fill="{t.accent}">{escape(eyebrow)}</text>

  <!-- Crisp Diagonal Link Arrow -->
  <g class="card-arrow-{card_id}-{t.name}" stroke="{t.muted}" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" fill="none">
    <line x1="406" y1="30" x2="415" y2="21" />
    <polyline points="408,21 415,21 415,28" />
  </g>

  <!-- Project Title -->
  <text x="22" y="57" font-family="{FONT_STACK}" font-size="17" font-weight="700" letter-spacing="-0.3" fill="{t.ink}">{escape(title)}</text>

  <!-- 2-Line Architectural Summary -->
  <text x="22" y="83" font-family="{FONT_STACK}" font-size="12.5" font-weight="400" fill="{t.muted}">{escape(line1)}</text>
  <text x="22" y="102" font-family="{FONT_STACK}" font-size="12.5" font-weight="400" fill="{t.muted}">{escape(line2)}</text>

  <!-- Tech Pills -->
{pills_markup}
</svg>
"""


def render_divider_svg(t: ThemePalette) -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="920" height="16" viewBox="0 0 920 16" role="img" aria-label="Section divider">
  <defs>
    <linearGradient id="div-l-{t.name}" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{t.border}" stop-opacity="0" />
      <stop offset="100%" stop-color="{t.border}" stop-opacity="1" />
    </linearGradient>
    <linearGradient id="div-r-{t.name}" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{t.border}" stop-opacity="1" />
      <stop offset="100%" stop-color="{t.border}" stop-opacity="0" />
    </linearGradient>
  </defs>
  <line x1="0" y1="8" x2="448" y2="8" stroke="url(#div-l-{t.name})" stroke-width="1" />
  <line x1="472" y1="8" x2="920" y2="8" stroke="url(#div-r-{t.name})" stroke-width="1" />
  <rect x="457" y="5" width="6" height="6" rx="1" fill="{t.canvas}" stroke="{t.accent}" stroke-width="1.4" />
</svg>
"""


def validate_xml(svg_text: str, path: Path) -> None:
    try:
        ET.fromstring(svg_text)
    except ET.ParseError as exc:
        raise RuntimeError(f"Invalid XML in {path}: {exc}") from exc


def main() -> None:
    repo_root = Path(__file__).resolve().parent.parent
    assets_dir = repo_root / "assets"
    assets_dir.mkdir(parents=True, exist_ok=True)

    cards = [
        (
            "pixloo",
            "01 · MOBILE / GPU",
            "Pixloo — Live Wallpaper Studio",
            "Hardware-accelerated Android WallpaperService with 6",
            "AGSL shaders, 30/60 FPS pacing & 90+ JVM unit tests.",
            ["Kotlin", "Jetpack Compose", "AGSL Shaders"],
        ),
        (
            "kalai",
            "02 · 3D WEBGL",
            "Kalai Tiles Gallery",
            "Interactive luxury showroom featuring particle-dissolve",
            "3D tile slabs, custom WebGL shaders & Lenis scroll.",
            ["React", "Three.js", "GSAP"],
        ),
        (
            "packture",
            "03 · FULL-STACK WEB",
            "Packture International",
            "Responsive client catalog platform with dynamic product",
            "variants, advanced filtering & live 3D color models.",
            ["React", "3D WebGL", "UI/UX"],
        ),
        (
            "todo",
            "04 · JAVA BACKEND",
            "Spring Boot Full-Stack Suite",
            "RESTful CRUD architecture built with Spring Data JPA,",
            "Hibernate, MySQL & modular React frontend.",
            ["Java", "Spring Boot", "MySQL"],
        ),
    ]

    generated: list[Path] = []
    for theme in (LIGHT, DARK):
        hero_path = assets_dir / f"hero-{theme.name}.svg"
        hero_svg = render_hero_svg(theme)
        validate_xml(hero_svg, hero_path)
        hero_path.write_text(hero_svg, encoding="utf-8")
        generated.append(hero_path)

        div_path = assets_dir / f"divider-{theme.name}.svg"
        div_svg = render_divider_svg(theme)
        validate_xml(div_svg, div_path)
        div_path.write_text(div_svg, encoding="utf-8")
        generated.append(div_path)

        for card_id, eyebrow, title, line1, line2, pills in cards:
            card_path = assets_dir / f"card-{card_id}-{theme.name}.svg"
            card_svg = render_project_card_svg(theme, card_id, eyebrow, title, line1, line2, pills)
            validate_xml(card_svg, card_path)
            card_path.write_text(card_svg, encoding="utf-8")
            generated.append(card_path)

    print(f"Generated and XML-validated {len(generated)} SVG assets in {assets_dir}")


if __name__ == "__main__":
    main()
