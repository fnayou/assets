#!/usr/bin/env bash
# Render a podsync cover from cover.svg in a one-shot container, so the result is the same on any machine with Docker.
# Usage: render.sh --image IMG --title TITLE --subtitle SUBTITLE --accent '#RRGGBB' --out OUT.png
set -euo pipefail

repo="$(cd "$(dirname "$0")/../.." && pwd)"
image="" out="" args=()
while [ $# -gt 0 ]; do
  case "$1" in
    --image) image="$2"; shift 2 ;;
    --out) out="$2"; shift 2 ;;
    *) args+=("$1"); shift ;;
  esac
done
if [ -z "$image" ] || [ -z "$out" ]; then
  echo "usage: $0 --image IMG --title TITLE --subtitle SUBTITLE --accent '#RRGGBB' --out OUT.png" >&2
  exit 2
fi

image_dir="$(cd "$(dirname "$image")" && pwd)"
mkdir -p "$(dirname "$out")"
out_dir="$(cd "$(dirname "$out")" && pwd)"

docker run --rm \
  -e HOST_UID="$(id -u)" -e HOST_GID="$(id -g)" -e OUT_NAME="$(basename "$out")" \
  -v "$repo:/repo:ro" -v "$image_dir:/in:ro" -v "$out_dir:/out" \
  alpine:3.21 sh -euc '
    apk add --no-cache -q python3 py3-pillow rsvg-convert fontconfig >/dev/null
    mkdir -p /usr/share/fonts/repo && cp /repo/fonts/*.ttf /usr/share/fonts/repo/ && fc-cache -f >/dev/null
    python3 /repo/podsync/template/render.py "$@"
    chown "$HOST_UID:$HOST_GID" "/out/$OUT_NAME"' render \
  --image "/in/$(basename "$image")" --out "/out/$(basename "$out")" ${args[@]+"${args[@]}"}
