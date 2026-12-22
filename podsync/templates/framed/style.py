"""Accent frame around a square main image, title box and subtitle tag at bottom-left (bolchegeek)."""

from pathlib import Path

# Must match cover.svg: fonts, sizes, the text's left padding inside each box, box left edge.
TITLE_FONT, TITLE_SIZE, TITLE_PAD = "Anton-Regular.ttf", 140, 40
SUBTITLE_FONT, SUBTITLE_SIZE, SUBTITLE_PAD = "IBMPlexSans-Regular.ttf", 95, 26
BOX_LEFT, MAX_WIDTH = 75, 1400 - 2 * 75


def add_arguments(p):
    p.add_argument("--image", required=True, type=Path, help="main image, ideally square, 1400px or more")
    p.add_argument("--title", required=True, help="podcast name, upper case")
    p.add_argument("--subtitle", required=True, help="short tag under the title, e.g. YT")
    p.add_argument("--accent", required=True, help="main color as #RRGGBB, taken from the image's logo")


def box(kit, text, font, size, pad, what):
    width = kit.width(text, font, size) + 2 * pad
    if width > MAX_WIDTH:
        raise SystemExit(f"{what} {text!r} is too wide ({width}px, max {MAX_WIDTH}px): shorten it")
    return str(width)


def tokens(a, kit):
    return {
        "ACCENT": kit.color(a.accent, "--accent"),
        "IMAGE": kit.image(a.image),
        "TITLE": kit.escape(a.title),
        "SUBTITLE": kit.escape(a.subtitle),
        "TITLE_BOX_WIDTH": box(kit, a.title, TITLE_FONT, TITLE_SIZE, TITLE_PAD, "title"),
        "SUBTITLE_BOX_WIDTH": box(kit, a.subtitle, SUBTITLE_FONT, SUBTITLE_SIZE, SUBTITLE_PAD, "subtitle"),
    }
