#!/usr/bin/env bash
set -euo pipefail

# Dev-only: renders docs/assets/banner-{dark,light}.png from
# docs/assets/banner.template.html, using the fonts and avatar bundled with
# the create-presentation skill. Needs python3 and Google Chrome.

REPO="$(cd "$(dirname "$0")/.." && pwd)"
ASSETS="$REPO/skills/productivity/create-presentation/assets"
OUT="$REPO/docs/assets"
CHROME="${CHROME:-/Applications/Google Chrome.app/Contents/MacOS/Google Chrome}"
TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT

python3 - "$ASSETS" "$OUT/banner.template.html" "$TMP" <<'PY'
import base64, sys
assets, template, tmp = sys.argv[1:]
b64 = lambda p: base64.b64encode(open(p, "rb").read()).decode()
html = (open(template).read()
  .replace("__SG__", b64(f"{assets}/fonts/SpaceGrotesk.woff2"))
  .replace("__NS__", b64(f"{assets}/fonts/NotoSans.woff2"))
  .replace("__FC__", b64(f"{assets}/fonts/FiraCode.woff2"))
  .replace("__AV__", b64(f"{assets}/brion-avatar-blue.png")))
for theme in ("dark", "light"):
    open(f"{tmp}/banner-{theme}.html", "w").write(html.replace("__THEME__", theme))
PY

for theme in dark light; do
  "$CHROME" --headless=new --disable-gpu --hide-scrollbars \
    --default-background-color=00000000 --force-device-scale-factor=2 \
    --window-size=800,420 --virtual-time-budget=4000 \
    --screenshot="$OUT/banner-$theme.png" "file://$TMP/banner-$theme.html" 2>/dev/null
  echo "wrote $OUT/banner-$theme.png"
done
