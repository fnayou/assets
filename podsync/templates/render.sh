#!/usr/bin/env bash
# Render a podsync cover from templates/<style>/ in a one-shot container, so the result is the same on any machine with Docker.
# Usage: render.sh --style STYLE --out OUT.png [--svg] [--image IMG] <style options>
#        render.sh --style STYLE --help     lists the style's options
#
# Fonts come from fonts/. A host-only font (licensed with the OS, never committed) is mounted
# read-only when this machine has it; styles that need one fail with a clear message without it.
set -euo pipefail

repo="$(cd "$(dirname "$0")/../.." && pwd)"
HOST_FONTS=(/System/Library/Fonts/Supplemental/Waseem.ttc)

image="" out="" args=()
while [ $# -gt 0 ]; do
  case "$1" in
    --image) image="$2"; shift 2 ;;
    --out) out="$2"; shift 2 ;;
    *) args+=("$1"); shift ;;
  esac
done

mounts=(-v "$repo:/repo:ro")
if [ -n "$image" ]; then
  mounts+=(-v "$(cd "$(dirname "$image")" && pwd):/in:ro")
  args+=(--image "/in/$(basename "$image")")
fi
out_name=""
if [ -n "$out" ]; then
  mkdir -p "$(dirname "$out")"
  mounts+=(-v "$(cd "$(dirname "$out")" && pwd):/out")
  out_name="$(basename "$out")"
  args+=(--out "/out/$out_name")
fi
# Docker Desktop does not share system folders, so host fonts travel through a temporary copy.
host_fonts="$(mktemp -d)"
trap 'rm -rf "$host_fonts"' EXIT
for font in "${HOST_FONTS[@]}"; do
  if [ -f "$font" ]; then cp "$font" "$host_fonts/"; fi
done
mounts+=(-v "$host_fonts:/hostfonts:ro")

docker run --rm \
  -e HOST_UID="$(id -u)" -e HOST_GID="$(id -g)" -e OUT_NAME="$out_name" \
  "${mounts[@]}" \
  alpine:3.21 sh -euc '
    apk add --no-cache -q python3 py3-pillow rsvg-convert fontconfig >/dev/null
    mkdir -p /usr/share/fonts/repo && cp /repo/fonts/*.ttf /usr/share/fonts/repo/
    cp /hostfonts/* /usr/share/fonts/repo/ 2>/dev/null || true
    fc-cache -f >/dev/null
    python3 /repo/podsync/templates/render.py "$@"
    if [ -n "$OUT_NAME" ]; then
      chown "$HOST_UID:$HOST_GID" /out/"${OUT_NAME%.*}".*
    fi' render ${args[@]+"${args[@]}"}
