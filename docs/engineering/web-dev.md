## What it does

`web-dev` is how I want an agent to do everyday web work: add a component, wire a page, fix a layout, hook up an API call or clean up CSS. It works in any framework (React, Next.js, Vue, Svelte, Angular or plain HTML, CSS and JS).

It makes the agent read the project before writing anything: framework, language, styling system, component library, package manager and script names. Then it looks for an existing component, hook, design token or utility before building a new one. Accessibility, the four data states (loading, empty, error, success) and mobile-first layout are part of the build, not a polish pass at the end.

It also treats the words in the interface as part of the build. No em dashes, no AI tells ("seamless", "robust", "leverage", "delve"), no rule-of-three padding and no emoji standing in for bullets. Buttons say what they do. New strings are written to match the voice already in the product.

The work is only done after a check in a real browser: the changed route loads, the console is clean, nothing overflows at a narrow width, and the new UI works with the keyboard alone. The full list is in [`references/review-checklist.md`](../../skills/engineering/web-dev/references/review-checklist.md).

## When to reach for it

The agent picks it up on its own for any web UI or front-end change. Type `/web-dev` to force it.

| Your situation | Reach for |
| --- | --- |
| Building or changing a component, page, route, form or style | `web-dev` |
| Reviewing web code for accessibility, performance or responsiveness | `web-dev` (its checklist) |
| Backend-only work with no UI | Not this skill |

## Common questions

**Will it add a new library?**

Not if the project already has something that does the job. Reusing the existing data layer, form library and design tokens is one of its main rules.

**What if it can't open a browser?**

It still runs the project's own typecheck and lint, then says which browser checks it could not do and why.

## It's working if

- The diff looks like the rest of the codebase: same imports, naming, styling approach and package manager.
- No new hard-coded colours or spacing values that bypass the design tokens.
- The agent's report lists the commands it ran and what it checked in the browser, and names anything left unverified.
- New interface copy reads like a person wrote it: no em dashes, no filler adjectives, no padded triples.
