## What it does

`create-banner` renders a banner image for a README, repo or project in my portfolio style. The banner has:

- a rounded card,
- a gradient mark tile,
- the title in Space Grotesk, with "by Brion Mario" underneath,
- a grainy band of bold geometric shapes,
- my portrait, cut out and standing over the band.

Every run writes a dark and a light PNG (1600×840) with transparent corners. A `<picture>` tag shows the variant that matches the reader's GitHub theme. The skill then adds that tag to the top of the README.

Everything is bundled: the template, fonts, portrait and a renderer script that needs only `python3` and Chrome. Four colour presets (`ocean`, `neon`, `sunset`, `forest`) let sibling repos share a look without being copies.

## When to reach for it

The agent picks it up when you ask for a banner, header image or cover image. Type `/create-banner` to force it.

| Your situation | Reach for |
| --- | --- |
| A repo README needs a header image | `create-banner` |
| Refreshing an old banner to match the others | `create-banner` (it replaces the old one) |
| A slide deck | [create-presentation](../../skills/productivity/create-presentation/SKILL.md) |

## Common questions

**Can I use a different photo?**

Yes. Pass `--avatar <path>`. Use a transparent PNG, or a photo on a flat cyan, blue, green or grey background. Pink, red or orange backgrounds are too close to skin tones and the cutout eats into the face.

**Can I leave the photo out?**

Yes, with `--avatar none`. The title then gets the full width.

**Why are there no tags or tool chips?**

They go stale as a project grows, so the skill leaves them out on purpose.

## It's working if

- You get both `banner-dark.png` and `banner-light.png`, and the README shows the right one in each GitHub theme.
- The title never runs under the portrait.
- The portrait edge is clean, with no holes in the face or hair.
