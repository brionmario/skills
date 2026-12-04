#!/usr/bin/env bash
set -euo pipefail
# Lists every skill as <bucket>/<name>.
REPO="$(cd "$(dirname "$0")/.." && pwd)"
find "$REPO/skills" -name SKILL.md | sed -E "s|$REPO/skills/||; s|/SKILL.md$||" | sort
