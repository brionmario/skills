## What it does

`thunderid-create-dx-task` files a Developer Experience issue in `thunder-id/thunderid`. It first asks which kind of issue you want:

- **Umbrella / Tracking**: a high-level issue for a whole SDK suite or DX initiative.
- **Ecosystem SDK**: the parent issue for one language or platform.
- **Individual SDK**: one SDK within an ecosystem.
- **Integration**: either an upstream contribution to another project, or a standalone package.
- **Improvement**: a change to existing behaviour.
- **Bug report**: something broken.

Each type has its own title format, body template and labels, built from the repo's own issue templates. The skill asks for everything that's missing in one go and offers the repo's open milestones as choices. It shows a full preview and creates the issue only after you confirm. It leaves the issue unassigned unless you name someone, and links it to umbrella issue `#1895` by default.

## When to reach for it

The agent picks it up when you ask to file a DX, SDK, integration or ThunderID issue. Type `/thunderid-create-dx-task` to force it.

| Your situation | Reach for |
| --- | --- |
| A new SDK, ecosystem or integration needs a tracking issue | `thunderid-create-dx-task` |
| An improvement or bug in ThunderID's developer experience | `thunderid-create-dx-task` |
| An issue in a repo other than `thunder-id/thunderid` | Not this skill |
| A documentation issue | Check the repo's `doc-issue.yml` template; this skill doesn't model it yet |

## Common questions

**Does it assign the issue to me?**

No. It assigns someone only when you name them for that issue.

**What if the repo's issue templates change?**

The skill links to the templates it was built from. Re-check them and update the matching type's fields in `SKILL.md`.

**Does it update the umbrella issue?**

No. After creating an SDK or integration issue, it reminds you to link the new issue in the umbrella issue's table.

## It's working if

- You get a preview with title, labels, assignee and milestone before anything is created.
- The labels match the issue type, for example `Type/Improvement` alone for an improvement.
- It ends with the new issue's URL.
