## What it does

`thunderid-create-pr` opens a pull request for a change that is already in a ThunderID repo's working tree. It exists because ThunderID repos don't use Conventional Commits, and each repo has its own PR template that has to be followed as written.

It works in this order:

1. **Checks the repo.** It confirms you're in a current ThunderID repo, not a stale clone, and whether `origin` is a fork of an `upstream` repo.
2. **Matches the commit style.** It reads recent history and writes plain, imperative commit messages to match.
3. **Squashes to one commit.** If the branch has several commits, it squashes them into one.
4. **Fills the PR template.** It finds the repo's own template and fills it in.
5. **Asks before opening.** It shows the title and body, and waits for your confirmation before pushing and opening the PR.

## When to reach for it

The agent picks it up when you ask to create a PR, open a pull request or push a change up in a ThunderID repo. Type `/thunderid-create-pr` to force it.

| Your situation | Reach for |
| --- | --- |
| A change in a ThunderID SDK or other ThunderID repo is ready | `thunderid-create-pr` |
| A PR in a non-ThunderID repo | Not this skill |
| Reviewing someone else's ThunderID PR | `/pr-review` from [brionmario/agents](https://github.com/brionmario/agents) |

## Common questions

**Which branch does the PR target?**

If `origin` is a fork, the PR targets `upstream`'s default branch. The skill checks the printed PR URL points at the upstream org, and passes `--repo` explicitly if not.

**Why did `gh pr edit` do nothing?**

On these repos it can fail with a Projects (classic) GraphQL error and silently skip the edit. The skill verifies edits with `gh pr view` and falls back to the REST API.

## It's working if

- The commit message is a plain sentence that looks like the rest of the repo's history, with no `feat:` or `fix:` prefix.
- The branch has exactly one commit.
- The PR body follows the repo's own template, not a generic Summary and Test plan.
