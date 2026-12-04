## What it does

`create-presentation` turns a script, outline or topic brief into a single-file HTML slide deck in my portfolio's design language: dark theme, bold typography, vivid purple and blue accents, and subtle glassy gradients.

Each slide fills exactly one viewport, with scroll-snap navigation, navigation dots and arrow-key controls. Every deck has a title slide and a closing or contact slide. The deck works offline: fonts and images are embedded or copied next to the HTML file, and nothing loads from the network.

The skill ships with my avatars, fonts, social and WSO2 logos, AI tool logos, profile links and slide templates, so decks about my work look consistent.

## When to reach for it

The agent picks it up when you ask for a deck or slides. Type `/create-presentation` to force it.

| Your situation | Reach for |
| --- | --- |
| A talk outline or script that needs slides | `create-presentation` |
| A quick deck about my work at WSO2 or an AI tooling topic | `create-presentation` (it has the logos) |
| A PowerPoint file someone else will edit | A `.pptx` skill instead |

## Common questions

**Which profile links go on the closing slide?**

The agent checks `references/links.md` and asks which ones fit the deck, rather than listing all of them.

**Can I open the deck without internet?**

Yes. Every `src`, `href` and `url()` points at a file next to the deck or at an embedded data URI.

## It's working if

- No slide scrolls inside itself; long content is split into more slides.
- The deck opens and looks right with the network turned off.
- It reads as a custom deck, not a generic template.
