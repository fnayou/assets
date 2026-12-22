"""Fill cover.svg and rasterize it to a 1400 x 1400 RGB PNG.

Runs inside the container started by render.sh (needs Pillow and rsvg-convert).
"""

import argparse
import base64
import re
import subprocess
import sys
import tempfile
from pathlib import Path
from xml.sax.saxutils import escape

from PIL import Image, ImageFont

HERE = Path(__file__).resolve().parent
FONTS = HERE.parents[1] / "fonts"
SIZE = 1400

# Must match cover.svg: fonts, font sizes and the text's left padding inside each box.
TITLE_FONT, TITLE_SIZE, TITLE_PAD = FONTS / "Anton-Regular.ttf", 140, 40
SUBTITLE_FONT, SUBTITLE_SIZE, SUBTITLE_PAD = FONTS / "IBMPlexSans-Regular.ttf", 95, 26
BOX_LEFT = 75
MAX_BOX_RIGHT = SIZE - BOX_LEFT  # keep the same margin on the right

MIME = {"JPEG": "image/jpeg", "PNG": "image/png", "WEBP": "image/webp", "GIF": "image/gif"}


def box_width(text: str, font: Path, size: int, pad: int, what: str) -> int:
    width = round(ImageFont.truetype(str(font), size).getlength(text)) + 2 * pad
    if BOX_LEFT + width > MAX_BOX_RIGHT:
        sys.exit(f"{what} {text!r} is too wide ({width}px, max {MAX_BOX_RIGHT - BOX_LEFT}px): shorten it")
    return width


def data_uri(path: Path) -> str:
    with Image.open(path) as img:
        fmt = img.format
        w, h = img.size
    if fmt not in MIME:
        sys.exit(f"unsupported image format {fmt} for {path}")
    if min(w, h) < SIZE - 60:
        print(f"warning: main image is {w}x{h}, smaller than the 1340px slot: it will be upscaled", file=sys.stderr)
    return f"data:{MIME[fmt]};base64,{base64.b64encode(path.read_bytes()).decode()}"


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--image", required=True, type=Path, help="main image, ideally square, 1400px or more")
    p.add_argument("--title", required=True, help="podcast name, upper case")
    p.add_argument("--subtitle", required=True, help="short tag under the title, e.g. YT")
    p.add_argument("--accent", required=True, help="main color as #RRGGBB")
    p.add_argument("--out", required=True, type=Path, help="output PNG path")
    a = p.parse_args()

    if not re.fullmatch(r"#[0-9A-Fa-f]{6}", a.accent):
        sys.exit(f"--accent must be #RRGGBB, got {a.accent!r}")

    svg = (HERE / "cover.svg").read_text()
    for key, value in {
        "ACCENT": a.accent.upper(),
        "IMAGE": data_uri(a.image),
        "TITLE": escape(a.title),
        "SUBTITLE": escape(a.subtitle),
        "TITLE_BOX_WIDTH": str(box_width(a.title, TITLE_FONT, TITLE_SIZE, TITLE_PAD, "title")),
        "SUBTITLE_BOX_WIDTH": str(box_width(a.subtitle, SUBTITLE_FONT, SUBTITLE_SIZE, SUBTITLE_PAD, "subtitle")),
    }.items():
        svg = svg.replace("{{" + key + "}}", value)

    with tempfile.TemporaryDirectory() as tmp:
        filled, raw = Path(tmp) / "cover.svg", Path(tmp) / "cover.png"
        filled.write_text(svg)
        subprocess.run(["rsvg-convert", "-w", str(SIZE), "-h", str(SIZE), "-o", str(raw), str(filled)], check=True)
        with Image.open(raw) as img:
            img.convert("RGB").save(a.out, "PNG", optimize=True)
    print(f"wrote {a.out} ({SIZE}x{SIZE})")


if __name__ == "__main__":
    main()
