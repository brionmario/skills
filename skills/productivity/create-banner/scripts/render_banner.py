#!/usr/bin/env python3
"""Render a branded banner as dark and light PNGs.

Writes <out>/<name>-dark.png and <out>/<name>-light.png (1600x840, 2x of an
800x420 layout, transparent rounded corners). Needs python3 and Google Chrome
or Chromium. No third-party Python packages.

Example:
  render_banner.py --title "Agent Skills" --mark "</>" --preset ocean --out docs/assets
"""

from __future__ import annotations

import argparse
import base64
import html
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

SKILL_DIR = Path(__file__).resolve().parent.parent
ASSETS = SKILL_DIR / "assets"

# Each preset sets the mark gradient and the six band colours plus two gradients.
PRESETS = {
    # purple + blue + cyan, with magenta and yellow accents
    "ocean": dict(
        mark_a="#7c3aed", mark_b="#3b82f6", mark_glow="rgba(124,58,237,.35)",
        c1="#ff44ee", c2="#3b82f6", c3="#7c3aed", c4="#ff44ee", c5="#ffd23f", c6="#36ddff",
        g1a="#36ddff", g1b="#3b82f6", g2a="#7c3aed", g2b="#3b82f6",
    ),
    # magenta + purple, with cyan and yellow accents
    "neon": dict(
        mark_a="#ff44ee", mark_b="#7c3aed", mark_glow="rgba(255,68,238,.35)",
        c1="#36ddff", c2="#7c3aed", c3="#7c3aed", c4="#36ddff", c5="#ffd23f", c6="#ff44ee",
        g1a="#ff44ee", g1b="#7c3aed", g2a="#7c3aed", g2b="#3b82f6",
    ),
    # warm: orange + magenta, with purple and yellow accents
    "sunset": dict(
        mark_a="#ff7a18", mark_b="#ff44ee", mark_glow="rgba(255,122,24,.35)",
        c1="#7c3aed", c2="#ff44ee", c3="#ff7a18", c4="#7c3aed", c5="#ffd23f", c6="#ff44ee",
        g1a="#ffd23f", g1b="#ff7a18", g2a="#ff7a18", g2b="#ff44ee",
    ),
    # cool: teal + green, with blue and yellow accents
    "forest": dict(
        mark_a="#10b981", mark_b="#3b82f6", mark_glow="rgba(16,185,129,.35)",
        c1="#3b82f6", c2="#10b981", c3="#0f766e", c4="#3b82f6", c5="#ffd23f", c6="#36ddff",
        g1a="#36ddff", g1b="#10b981", g2a="#0f766e", g2b="#10b981",
    ),
}


def b64(path: Path) -> str:
    return base64.b64encode(path.read_bytes()).decode()


def find_chrome(explicit: str | None) -> str:
    candidates = [
        explicit,
        os.environ.get("CHROME"),
        "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
        "/Applications/Chromium.app/Contents/MacOS/Chromium",
        shutil.which("google-chrome"),
        shutil.which("google-chrome-stable"),
        shutil.which("chromium"),
        shutil.which("chromium-browser"),
    ]
    for c in candidates:
        if c and Path(c).exists():
            return c
    sys.exit("error: Chrome or Chromium not found. Pass --chrome or set CHROME.")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--title", required=True, help="Main title, e.g. 'Agent Skills'")
    ap.add_argument("--author", default="Brion Mario", help="Shown as 'by <author>'. Empty string hides the line.")
    ap.add_argument("--mark", default="</>", help="Short text in the mark tile, 1 to 3 characters work best")
    ap.add_argument("--preset", default="ocean", choices=sorted(PRESETS))
    ap.add_argument("--avatar", default=str(ASSETS / "avatar.png"),
                    help="Portrait on a flat background (keyed out) or a transparent PNG. 'none' to omit.")
    ap.add_argument("--crop-top", type=float, default=0.11, help="Fraction of the avatar to trim from the top")
    ap.add_argument("--out", default=".", help="Output directory")
    ap.add_argument("--name", default="banner", help="Output file prefix")
    ap.add_argument("--themes", default="dark,light", help="Comma-separated: dark, light")
    ap.add_argument("--chrome", help="Path to Chrome or Chromium")
    ap.add_argument("--keep-html", action="store_true", help="Also write the rendered HTML next to the PNGs")
    args = ap.parse_args()

    use_avatar = args.avatar.lower() != "none"
    if use_avatar and not Path(args.avatar).is_file():
        sys.exit(f"error: avatar not found: {args.avatar}")

    p = PRESETS[args.preset]
    palette = ";".join([
        f"--mark-a:{p['mark_a']}", f"--mark-b:{p['mark_b']}", f"--mark-glow:{p['mark_glow']}",
        *(f"--c{i}:{p[f'c{i}']}" for i in range(1, 7)),
        f"--g1a:{p['g1a']}", f"--g1b:{p['g1b']}", f"--g2a:{p['g2a']}", f"--g2b:{p['g2b']}",
    ]) + ";"

    # Shrink long titles so they never run under the portrait.
    title_len = len(args.title)
    title_size = 34 if title_len <= 18 else 30 if title_len <= 24 else 26
    subtitle = f'<div class="t2">by <b>{html.escape(args.author)}</b></div>' if args.author else ""

    tpl = (ASSETS / "banner.template.html").read_text()
    page = (tpl
        .replace("__SG__", b64(ASSETS / "fonts" / "SpaceGrotesk.woff2"))
        .replace("__NS__", b64(ASSETS / "fonts" / "NotoSans.woff2"))
        .replace("__FC__", b64(ASSETS / "fonts" / "FiraCode.woff2"))
        .replace("__PALETTE__", palette)
        .replace("__MARK__", html.escape(args.mark))
        .replace("__TITLE__", html.escape(args.title))
        .replace("__TITLE_SIZE__", str(title_size))
        .replace("__SUBTITLE__", subtitle)
        .replace("__HEAD_RIGHT__", "330" if use_avatar else "52")
        .replace("__CROP_TOP__", str(args.crop_top))
        .replace("__AVATAR_CANVAS__", '<canvas id="who"></canvas>' if use_avatar else "")
        .replace("__AVATAR_SRC__", f"data:image/png;base64,{b64(Path(args.avatar))}" if use_avatar else ""))

    out = Path(args.out).resolve()
    out.mkdir(parents=True, exist_ok=True)
    chrome = find_chrome(args.chrome)

    with tempfile.TemporaryDirectory() as tmp:
        for theme in [t.strip() for t in args.themes.split(",") if t.strip()]:
            if theme not in ("dark", "light"):
                sys.exit(f"error: unknown theme {theme!r}")
            src = Path(tmp) / f"{args.name}-{theme}.html"
            src.write_text(page.replace("__THEME__", theme))
            png = out / f"{args.name}-{theme}.png"
            subprocess.run([
                chrome, "--headless=new", "--disable-gpu", "--hide-scrollbars",
                "--default-background-color=00000000", "--force-device-scale-factor=2",
                "--window-size=800,420", "--virtual-time-budget=4000",
                f"--screenshot={png}", src.as_uri(),
            ], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            if args.keep_html:
                shutil.copy(src, out / src.name)
            print(f"wrote {png}")


if __name__ == "__main__":
    main()
