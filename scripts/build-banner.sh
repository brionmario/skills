#!/usr/bin/env bash
set -euo pipefail

# Dev-only: renders docs/assets/banner-{dark,light}.png with the
# create-banner skill in this repo. Needs python3 and Google Chrome.

REPO="$(cd "$(dirname "$0")/.." && pwd)"

python3 "$REPO/skills/productivity/create-banner/scripts/render_banner.py" \
  --title "Agent Skills" --mark "</>" --preset ocean \
  --out "$REPO/docs/assets" --name banner
