#!/usr/bin/env python3
"""Check every asset type directory against its guidelines.yml.

An asset type directory is any top-level directory that is not tooling (see TOOLING).
Each one needs a README.md and a guidelines.yml; each file at its top level must match
the `files` rules. Subdirectories such as template/ are not assets and are skipped.

Run through the toolbox: scripts/toolbox.sh python3 scripts/check_assets.py
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

import yaml
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
TOOLING = {"brand", "fonts", "scripts"}
NOT_ASSETS = {"README.md", "AGENTS.md", "CLAUDE.md", "guidelines.yml"}
HEX = re.compile(r"^#[0-9A-Fa-f]{6}$")
COLOR_WORDS = {"per-asset", "none"}
TITLE_WORDS = {"required", "optional", "none"}


def check_guidelines(rules: object, type_dir: Path) -> list[str]:
    if not isinstance(rules, dict):
        return ["guidelines.yml must be a mapping"]
    problems = []
    if not isinstance(rules.get("usage"), str) or not rules["usage"].strip():
        problems.append("usage: required text")
    files = rules.get("files")
    if not isinstance(files, dict):
        return problems + ["files: required mapping"]
    for key in ("name", "extension", "format"):
        if not isinstance(files.get(key), str):
            problems.append(f"files.{key}: required text")
    for key in ("width", "height"):
        if key in files and not (isinstance(files[key], int) and files[key] > 0):
            problems.append(f"files.{key}: must be a positive integer")
    if isinstance(files.get("name"), str):
        try:
            re.compile(files["name"])
        except re.error as error:
            problems.append(f"files.name: invalid pattern ({error})")
    if isinstance(files.get("extension"), str) and not files["extension"].startswith("."):
        problems.append("files.extension: must start with a dot")
    for key, value in (rules.get("colors") or {}).items():
        if key not in ("main", "second"):
            problems.append(f"colors.{key}: unknown key, use main or second")
        elif not (isinstance(value, str) and (HEX.match(value) or value in COLOR_WORDS)):
            problems.append(f"colors.{key}: must be #RRGGBB, per-asset or none")
    for key, value in (rules.get("titles") or {}).items():
        if key not in ("main", "second"):
            problems.append(f"titles.{key}: unknown key, use main or second")
        elif value not in TITLE_WORDS:
            problems.append(f"titles.{key}: must be required, optional or none")
    template = rules.get("template")
    if template is not None and not (isinstance(template, str) and (type_dir / template).is_file()):
        problems.append(f"template: {template!r} is not a file in {type_dir.name}/")
    return problems


def check_file(path: Path, files: dict) -> list[str]:
    problems = []
    if path.suffix != files["extension"]:
        problems.append(f"extension is {path.suffix or 'missing'}, expected {files['extension']}")
    if not re.fullmatch(files["name"], path.stem):
        problems.append(f"name {path.stem!r} does not match {files['name']}")
    try:
        with Image.open(path) as img:
            fmt, (width, height) = img.format, img.size
    except Exception as error:  # Pillow raises several types for unreadable files
        return problems + [f"not a readable image ({error.__class__.__name__})"]
    if fmt != files["format"]:
        problems.append(f"format is {fmt}, expected {files['format']}")
    if "width" in files and width != files["width"]:
        problems.append(f"width is {width}, expected {files['width']}")
    if "height" in files and height != files["height"]:
        problems.append(f"height is {height}, expected {files['height']}")
    return problems


def main() -> int:
    failed = False
    type_dirs = sorted(
        p for p in ROOT.iterdir() if p.is_dir() and not p.name.startswith(".") and p.name not in TOOLING
    )
    for type_dir in type_dirs:
        problems: list[str] = []
        for required in ("README.md", "guidelines.yml"):
            if not (type_dir / required).is_file():
                problems.append(f"missing {required}")
        count = 0
        if (type_dir / "guidelines.yml").is_file():
            rules = yaml.safe_load((type_dir / "guidelines.yml").read_text(encoding="utf-8"))
            rule_problems = check_guidelines(rules, type_dir)
            problems += [f"guidelines.yml: {p}" for p in rule_problems]
            if not rule_problems:
                for path in sorted(type_dir.iterdir()):
                    if path.is_file() and not path.name.startswith(".") and path.name not in NOT_ASSETS:
                        count += 1
                        problems += [f"{path.name}: {p}" for p in check_file(path, rules["files"])]
        if problems:
            failed = True
            for problem in problems:
                print(f"{type_dir.name}/ {problem}", file=sys.stderr)
        else:
            print(f"{type_dir.name}/ ok ({count} files)")
    if not type_dirs:
        print("no asset type directories found", file=sys.stderr)
        return 1
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
