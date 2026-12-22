"""Accent frame, see-through title box in Anton and a light tag in IBM Plex Sans at bottom-left (blast covers)."""

from pathlib import Path

# Must match cover.svg. Measured on the blast covers.
TITLE_FONT, TITLE_SIZE = "Anton-Regular.ttf", 128
TITLE_PAD, LINE_HEIGHT, FIRST_BASELINE = 43, 140, 164  # FIRST_BASELINE: from the box top
TAG_FONT, TAG_SIZE, TAG_PAD = "IBMPlexSans-Regular.ttf", 60, 26
BOX_LEFT, BOX_BOTTOM, TEXT_LEFT = 72, 1170, 115
MAX_LINES, MAX_WIDTH = 5, 1370 - 40 - BOX_LEFT


def add_arguments(p):
    p.add_argument("--image", required=True, type=Path, help="main image, ideally square, 1400px or more")
    p.add_argument("--title", required=True, help="episode or show title; '|' breaks the line, e.g. 'LE PEUPLE A|SES RAISONS'")
    p.add_argument("--tag", default="blast", help="tag under the title (default: blast)")
    p.add_argument("--accent", default="#FC5244", help="frame and title box color (default: #FC5244)")
    p.add_argument("--ink", default="#2B2222", help="title and tag text color (default: #2B2222)")


def tokens(a, kit):
    lines = [line.strip() for line in a.title.split("|") if line.strip()]
    if not 1 <= len(lines) <= MAX_LINES:
        raise SystemExit(f"title needs 1 to {MAX_LINES} lines, got {len(lines)}")
    width = max(kit.width(line, TITLE_FONT, TITLE_SIZE) for line in lines) + 2 * TITLE_PAD
    if width > MAX_WIDTH:
        raise SystemExit(f"a title line is too wide ({width}px, max {MAX_WIDTH}px): break it with '|'")
    height = len(lines) * LINE_HEIGHT + 80
    top = BOX_BOTTOM - height
    tspans = "".join(
        f'<tspan x="{TEXT_LEFT}" y="{top + FIRST_BASELINE + i * LINE_HEIGHT}">{kit.escape(line)}</tspan>'
        for i, line in enumerate(lines)
    )
    return {
        "ACCENT": kit.color(a.accent, "--accent"),
        "INK": kit.color(a.ink, "--ink"),
        "IMAGE": kit.image(a.image),
        "TITLE_LINES": tspans,
        "TITLE_BOX_Y": str(top),
        "TITLE_BOX_WIDTH": str(width),
        "TITLE_BOX_HEIGHT": str(height),
        "TAG": kit.escape(a.tag),
        "TAG_BOX_WIDTH": str(kit.width(a.tag, TAG_FONT, TAG_SIZE) + 2 * TAG_PAD),
    }
