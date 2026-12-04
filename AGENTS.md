# Maintaining this repo

Skills live in bucket folders under `skills/`:

- `engineering/`: code work
- `productivity/`: non-code work
- `thunderid/`: maintaining ThunderID (issues, PRs in ThunderID repos)
- `in-progress/`: public on purpose, still being shaped, not shipped in the plugin
- `deprecated/`: no longer used

`engineering/`, `productivity/` and `thunderid/` are the **promoted** buckets. Every skill in them must have:

1. an entry in `.claude-plugin/plugin.json`'s `skills` array (the plugin ships exactly the promoted set),
2. a line in the top-level `README.md`, with the skill name linked to its `SKILL.md`,
3. a line in its bucket's `README.md`, with the skill name linked to its `SKILL.md`,
4. a docs page at `docs/<bucket>/<skill-name>.md`.

Skills in `in-progress/` and `deprecated/` appear in none of those, except their own bucket `README.md`.

The top-level and promoted bucket `README.md`s group skills into **User-invoked** and **Model-invoked**. A user-invoked skill sets `disable-model-invocation: true` in its frontmatter; everything else is model-invoked.

A docs page has four sections, in this order: **What it does**, **When to reach for it**, **Common questions**, **It's working if**. When you add, rename or change what a promoted skill does, update its docs page too.

Skills in `thunderid/` keep a `thunderid-` name prefix so they stay distinct from general skills. Agents live in `brionmario/agents`, not here.

## Releasing

Bump `version` in `.claude-plugin/plugin.json`, `.claude-plugin/marketplace.json` (`metadata.version`) and `.codex-plugin/plugin.json` together. Run `claude plugin validate .` after touching any manifest.

## Local use

`scripts/link-skills.sh` symlinks every skill except `deprecated/` into `~/.claude/skills` and `~/.agents/skills`. Re-run it after adding, removing or renaming a skill.
