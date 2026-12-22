"""Fill a cover style's cover.svg and rasterize it to a 1400 x 1400 RGB PNG.

    render.py --style <name> --out OUT.png [--svg] <style options>

Each style lives in templates/<name>/: cover.svg holds {{TOKENS}}, style.py declares its
options (add_arguments) and returns the token values (tokens). --svg also writes the
filled, editable SVG next to the PNG. Runs inside the container started by render.sh.
"""

from __future__ import annotations

import argparse
import base64
import importlib.util
import re
import subprocess
import sys
import tempfile
from pathlib import Path
from xml.sax.saxutils import escape

from PIL import Image, ImageFont

HERE = Path(__file__).resolve().parent
FONTS = HERE.parents[1] / "fonts"
HOST_FONTS = Path("/hostfonts")
SIZE = 1400
MIME = {"JPEG": "image/jpeg", "PNG": "image/png", "WEBP": "image/webp", "GIF": "image/gif"}
HEX = re.compile(r"#[0-9A-Fa-f]{6}")


class Kit:
    """Helpers a style's tokens() uses."""

    escape = staticmethod(escape)

    @staticmethod
    def font(name: str, size: int) -> ImageFont.FreeTypeFont:
        for folder in (FONTS, HOST_FONTS):
            if (folder / name).is_file():
                return ImageFont.truetype(str(folder / name), size)
        sys.exit(f"font {name} is missing: put it in fonts/, or for a host-only font see render.sh")

    @classmethod
    def width(cls, text: str, name: str, size: int) -> int:
        return round(cls.font(name, size).getlength(text))

    @staticmethod
    def color(value: str, option: str) -> str:
        if not HEX.fullmatch(value):
            sys.exit(f"{option} must be #RRGGBB, got {value!r}")
        return value.upper()

    @staticmethod
    def image(path: Path) -> str:
        with Image.open(path) as img:
            fmt, (w, h) = img.format, img.size
        if fmt not in MIME:
            sys.exit(f"unsupported image format {fmt} for {path}")
        if min(w, h) < SIZE - 60:
            print(f"warning: {path.name} is {w}x{h}, smaller than the cover: it will be upscaled", file=sys.stderr)
        return f"data:{MIME[fmt]};base64,{base64.b64encode(path.read_bytes()).decode()}"


def load_style(name: str):
    path = HERE / name / "style.py"
    if not path.is_file():
        styles = sorted(p.parent.name for p in HERE.glob("*/style.py"))
        sys.exit(f"unknown style {name!r}; styles: {', '.join(styles)}")
    spec = importlib.util.spec_from_file_location(f"style_{name}", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def main() -> None:
    pre = argparse.ArgumentParser(add_help=False)
    pre.add_argument("--style", required=True)
    known, _ = pre.parse_known_args()
    style = load_style(known.style)

    p = argparse.ArgumentParser(description=f"{known.style}: {style.__doc__.strip().splitlines()[0]}")
    p.add_argument("--style", required=True)
    p.add_argument("--out", required=True, type=Path, help="output PNG path")
    p.add_argument("--svg", action="store_true", help="also write the filled SVG next to the PNG")
    style.add_arguments(p)
    args = p.parse_args()

    svg = (HERE / known.style / "cover.svg").read_text(encoding="utf-8")
    for key, value in style.tokens(args, Kit).items():
        svg = svg.replace("{{" + key + "}}", value)
    leftover = re.search(r"\{\{[A-Z_]+\}\}", svg)
    if leftover:
        sys.exit(f"style {known.style} left {leftover.group(0)} unfilled")

    with tempfile.TemporaryDirectory() as tmp:
        filled, raw = Path(tmp) / "cover.svg", Path(tmp) / "cover.png"
        filled.write_text(svg, encoding="utf-8")
        subprocess.run(["rsvg-convert", "-w", str(SIZE), "-h", str(SIZE), "-o", str(raw), str(filled)], check=True)
        with Image.open(raw) as img:
            img.convert("RGB").save(args.out, "PNG", optimize=True)
    print(f"wrote {args.out} ({SIZE}x{SIZE})")
    if args.svg:
        args.out.with_suffix(".svg").write_text(svg, encoding="utf-8")
        print(f"wrote {args.out.with_suffix('.svg')}")


if __name__ == "__main__":
    main()
