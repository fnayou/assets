"""Full-bleed photo with a two-tone brush stroke holding a Waseem title (taachabchay)."""

from pathlib import Path

TITLE_FONT = "Waseem.ttc"  # ships with macOS; render.sh mounts it from the host


def add_arguments(p):
    p.add_argument("--image", required=True, type=Path, help="main photo, 1400px or more on its short side")
    p.add_argument("--title", required=True, help="title, Arabic or Latin; keep it short, the stroke is ~850px wide")
    p.add_argument("--brush", default="#FF5E73", help="brush stroke color (default: #FF5E73)")
    p.add_argument("--brush-shadow", default="#BE2136", help="shadow stroke color (default: #BE2136)")
    p.add_argument("--ink", default="#FFFFFF", help="title color (default: #FFFFFF)")


def tokens(a, kit):
    kit.font(TITLE_FONT, 240)  # fails early with a clear message when the host font is missing
    return {
        "IMAGE": kit.image(a.image),
        "TITLE": kit.escape(a.title),
        "BRUSH": kit.color(a.brush, "--brush"),
        "BRUSH_SHADOW": kit.color(a.brush_shadow, "--brush-shadow"),
        "INK": kit.color(a.ink, "--ink"),
    }
