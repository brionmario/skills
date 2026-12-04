---
name: create-banner
description: Create a branded banner image (README header, repo social preview, profile or project banner) in Brion Mario's portfolio style, with dark and light variants. Use when asked to make, add or update a banner, header image or cover image for a README, GitHub repo or project.
---

# Create a banner

Renders an 800×420 banner at 2× (1600×840 PNG) in Brion's portfolio style: a rounded dark or light card, a gradient mark tile, the title in Space Grotesk, "by Brion Mario" in Noto Sans, a grainy band of bold geometric shapes, and Brion's portrait cut out and standing over the band. It always renders a dark and a light variant with transparent corners, so it sits cleanly on either GitHub theme.

Everything it needs is in this skill: the template, fonts and portrait are in `assets/`, and the renderer is `scripts/render_banner.py`. It needs `python3` and Google Chrome or Chromium; no Python packages.

## Step 1: Decide the content

Ask only for what you can't infer from the repo or the request.

- **Title**: the project or repo name as people say it ("Agent Skills", "Agents"). Keep it short; long titles are shrunk automatically.
- **Mark**: 1 to 3 characters in the tile. Pick something that hints at the project: `</>` for code or skills, `>_` for CLI or agents, `bm` for personal, an initial otherwise.
- **Preset**: the colour scheme. Give sibling repos different presets so they read as a family, not copies.
  - `ocean`: purple, blue and cyan (used by `brionmario/skills`)
  - `neon`: magenta and purple (used by `brionmario/agents`)
  - `sunset`: orange and magenta
  - `forest`: teal and green
- **Portrait**: Brion's portrait by default. Pass `--avatar none` for a banner without a person, or `--avatar <path>` for another portrait.
- **Author line**: "by Brion Mario" by default. `--author ""` hides it.

Do not add tags, chips or lists of tools to the banner. They go stale as the project grows.

## Step 2: Render

```bash
python3 <this skill's directory>/scripts/render_banner.py \
  --title "Agent Skills" --mark "</>" --preset ocean \
  --out docs/assets --name banner
```

This writes `docs/assets/banner-dark.png` and `docs/assets/banner-light.png`. Use `docs/assets/` unless the repo already keeps images somewhere else (`.github/`, `assets/`, `public/`).

### Portrait rules

The renderer keys out a flat background colour sampled from the portrait's top-left pixel, or uses the alpha channel if the image is already transparent.

- Good backgrounds: cyan, blue, green, grey. The bundled portrait has a cyan background.
- Bad backgrounds: pink, magenta, red, orange or beige. They're too close to skin tones, and the key eats into the face.
- If the head is cut off or there's too much space above it, adjust `--crop-top` (default `0.11`, the fraction trimmed from the top).

## Step 3: Look at it

Open both PNGs and check them before using them:

- The title doesn't run under the portrait.
- The portrait edge is clean, with no holes in the face or hair.
- Nothing important is cut off at the bottom or sides.

Fix and re-render if anything is off.

## Step 4: Add it to the README

Put it at the very top of the README, above the `#` heading, using `<picture>` so GitHub picks the variant matching the reader's theme:

```html
<p>
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./docs/assets/banner-dark.png">
    <source media="(prefers-color-scheme: light)" srcset="./docs/assets/banner-light.png">
    <img alt="<Title> by Brion Mario" src="./docs/assets/banner-dark.png" width="400">
  </picture>
</p>
```

If the README already has a banner, replace it rather than adding a second one, and delete the old image files if nothing else references them.

If the repo should be able to rebuild the banner later, add a short `scripts/build-banner.sh` that runs the same `render_banner.py` command, and say in your report that it depends on this skill being installed.
