"""Tiled arabesque background with a Waseem title on its cream area (hadoutaarabiya)."""

from pathlib import Path

HERE = Path(__file__).resolve().parent
TITLE_FONT = "Waseem.ttc"  # ships with macOS; render.sh mounts it from the host


def add_arguments(p):
    p.add_argument("--title", required=True, help="title, Arabic; the cream area fits about 720px of text")
    p.add_argument("--ink", default="#00C8D7", help="title color (default: #00C8D7)")
    p.add_argument("--image", type=Path, default=HERE / "background.png",
                   help="background, square 1400px (default: the arabesque pattern)")


def tokens(a, kit):
    kit.font(TITLE_FONT, 240)  # fails early with a clear message when the host font is missing
    return {
        "BACKGROUND": kit.image(a.image),
        "TITLE": kit.escape(a.title),
        "INK": kit.color(a.ink, "--ink"),
    }
