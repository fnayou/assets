#!/usr/bin/env bash
# Run a command from the repository root in a one-shot container that has every tool the tasks need,
# so checks and generated files are the same on any machine with Docker.
# Usage: scripts/toolbox.sh python3 scripts/check_assets.py
set -euo pipefail

repo="$(cd "$(dirname "$0")/.." && pwd)"

docker run --rm \
  -e HOST_UID="$(id -u)" -e HOST_GID="$(id -g)" \
  -v "$repo:/repo" -w /repo \
  alpine:3.21 sh -euc '
    apk add --no-cache -q python3 py3-pillow py3-yaml py3-fonttools rsvg-convert fontconfig su-exec >/dev/null
    mkdir -p /usr/share/fonts/repo && cp /repo/fonts/*.ttf /usr/share/fonts/repo/ && fc-cache -f >/dev/null
    export HOME=/tmp
    exec su-exec "$HOST_UID:$HOST_GID" "$@"' toolbox "$@"
