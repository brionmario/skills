#!/usr/bin/env bash
set -euo pipefail

# Dev-only: links every skill in this repo into the local skill directories:
#   ~/.claude/skills   Claude Code
#   ~/.agents/skills   Codex and other Agent Skills-compatible tools
# Each entry is a symlink into this repo, so `git pull` keeps them current.
# Re-run after adding, removing or renaming a skill.
# `deprecated/` is skipped. `in-progress/` is linked on purpose, so I can try it.

REPO="$(cd "$(dirname "$0")/.." && pwd)"
DESTS=("$HOME/.claude/skills" "$HOME/.agents/skills")

names=()
srcs=()
while IFS= read -r -d '' skill_md; do
  src="$(dirname "$skill_md")"
  names+=("$(basename "$src")")
  srcs+=("$src")
done < <(find "$REPO/skills" -name SKILL.md -not -path '*/deprecated/*' -print0)

for DEST in "${DESTS[@]}"; do
  mkdir -p "$DEST"
  for i in "${!names[@]}"; do
    target="$DEST/${names[$i]}"
    if [ -e "$target" ] && [ ! -L "$target" ]; then
      echo "skip ${names[$i]}: $target exists and is not a symlink" >&2
      continue
    fi
    ln -sfn "${srcs[$i]}" "$target"
    echo "linked ${names[$i]} -> ${srcs[$i]} ($DEST)"
  done
done
