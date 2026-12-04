<p>
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./docs/assets/banner-dark.png">
    <source media="(prefers-color-scheme: light)" srcset="./docs/assets/banner-light.png">
    <img alt="Agent Skills by Brion Mario" src="./docs/assets/banner-dark.png" width="400">
  </picture>
</p>

# Skills

[![Claude Code](https://img.shields.io/badge/Claude%20Code-D97757?logo=claude&logoColor=white)](https://code.claude.com)
[![Codex CLI](https://img.shields.io/badge/Codex%20CLI-000000?logo=openai&logoColor=white)](https://developers.openai.com/codex)
[![Agent Skills](https://img.shields.io/badge/Agent%20Skills-open%20standard-6E56CF)](https://github.com/anthropics/skills)

The agent skills I use every day. They are small, plain [Agent Skills](https://github.com/anthropics/skills), so they work in Claude Code, Codex, Copilot, Cursor and any other tool that reads `SKILL.md`. Take them, change them, make them yours.

Looking for something else?

- **ThunderID skills for developers** (install, framework integrations): [thunder-id/skills](https://github.com/thunder-id/skills)
- **Agents** (PR reviewer with my review rules): [brionmario/agents](https://github.com/brionmario/agents)

## Installation

A plugin updates itself. The manual options copy or link files that you update yourself. Pick one per tool, or you'll get every skill twice.

<details>
<summary><strong>Claude Code</strong></summary>

```
/plugin marketplace add brionmario/skills
/plugin install brionmario-skills@brionmario
```

For local development, point Claude Code at your checkout instead:

```bash
claude --plugin-dir /path/to/skills
```

</details>

<details>
<summary><strong>Codex</strong></summary>

```bash
codex plugins marketplace add https://github.com/brionmario/skills.git
codex plugins install brionmario-skills
```

Restart Codex if a newly installed skill doesn't show up.

</details>

<details>
<summary><strong>Any other agent, or editable files</strong></summary>

```bash
npx skills@latest add brionmario/skills
```

Or clone the repo and link every skill into `~/.claude/skills` and `~/.agents/skills`:

```bash
git clone https://github.com/brionmario/skills.git && ./skills/scripts/link-skills.sh
```

</details>

## Skills

### Engineering

[All engineering skills](./skills/engineering/README.md)

**Model-invoked**

- **[web-dev](./skills/engineering/web-dev/SKILL.md)**: Everyday frontend and full-stack web work in any framework, ending with an accessibility, performance and responsive check in a real browser. [Docs](./docs/engineering/web-dev.md)

### Productivity

[All productivity skills](./skills/productivity/README.md)

**Model-invoked**

- **[create-banner](./skills/productivity/create-banner/SKILL.md)**: Render a README or repo banner in my portfolio style, in dark and light variants, with my portrait over a bold geometric band. [Docs](./docs/productivity/create-banner.md)
- **[create-presentation](./skills/productivity/create-presentation/SKILL.md)**: Turn a script, outline or topic into a self-contained HTML slide deck in my portfolio's design language. [Docs](./docs/productivity/create-presentation.md)

### ThunderID

[All ThunderID skills](./skills/thunderid/README.md)

**Model-invoked**

- **[thunderid-create-dx-task](./skills/thunderid/thunderid-create-dx-task/SKILL.md)**: File a Developer Experience issue in `thunder-id/thunderid` (umbrella, ecosystem SDK, SDK, integration, improvement or bug) from the repo's own templates. [Docs](./docs/thunderid/thunderid-create-dx-task.md)
- **[thunderid-create-pr](./skills/thunderid/thunderid-create-pr/SKILL.md)**: Open a pull request in a ThunderID repo using that repo's commit style and PR template, as a single commit. [Docs](./docs/thunderid/thunderid-create-pr.md)

## Adding a skill

1. Create `skills/<bucket>/<skill-name>/SKILL.md` (frontmatter needs `name` and `description`). Start in `in-progress/` if it isn't ready.
2. Test it locally with `claude --plugin-dir .`, then `/reload-plugins` after changes.
3. When it's ready, move it to `engineering/`, `productivity/` or `thunderid/` and follow the checklist in [AGENTS.md](./AGENTS.md): plugin manifest, both READMEs and a docs page.
