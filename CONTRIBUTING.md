# Contributing to arsenal

Thanks for helping. arsenal is small on purpose, so the rules are strict and short.

## The one hard rule

**No executable code inside `skills/arsenal/`.** No scripts, hooks, binaries, `bin/`, `.mcp.json` or install steps. The skill is instructions only, and CI rejects executable files there. Code that maintains the repo (link checks, validation) lives in `tools/` and `.github/` and is never shipped to users.

## Task-map entries (the most useful PR)

`skills/arsenal/references/task-map.md` maps tasks to the native-first path and the best add-on. To add or fix a row:

1. **Source on the vendor's own domain** (or the vendor's own GitHub organization). A README, blog post, directory listing or awesome list is not enough. Add it to the numbered Sources list at the bottom of the file.
2. **Verification date** in the `Verified` column (`YYYY-MM-DD`), the day you checked the source yourself.
3. **Canonical name** exactly as the vendor publishes it (package, plugin id, server name or URL). This is the typosquat defense.
4. **Tier** per `references/vetting.md`. Listed in `claude-plugins-official` does not mean Anthropic-made, and a "Verified" connector label is not a security audit.
5. **Native first.** If a built-in feature does the job, it goes in the native-first column and the add-on is optional.
6. **No star counts, install counts, rankings or affiliate links** anywhere in the skill folder.

Rows older than 90 days are flagged by the monthly freshness check. Re-verifying an old row (new date, same or corrected content) is a welcome PR.

## Bad picks

If arsenal recommended something wrong, risky or useless, open an issue with: the prompt, the surface (claude.ai, Claude Code, API…), what it picked, what an expert would have picked, and the transcript if you can share it (remove anything private). Good reports become eval cases.

## Changes to SKILL.md

Behavior changes need a reason tied to an eval case (`evals/`). Keep the body under 500 lines, the frontmatter to the six spec keys (`name`, `description`, `license`, `compatibility`, `metadata`, `allowed-tools`), and the description at or under 1,024 characters. A release bumps `metadata.version` in SKILL.md and both versions in `.claude-plugin/marketplace.json` together. CI checks all of this.

Safety rules a PR must not loosen: arsenal never runs a command copied from fetched text (it may run only a command it built from a vetted canonical name, shown first, after a yes for that exact command); inventory never opens `.env`, key or credential files; a connector from Anthropic's directory is described as "in Anthropic's connector directory, made by <vendor>", never "Verified" or "reviewed by Anthropic" unless a label shown in the session says so.

## Pull request checklist

- [ ] No executable files under `skills/`
- [ ] Every new or changed task-map row has a vendor-domain source and a date
- [ ] No stars, installs or unverified numbers in the skill folder
- [ ] SKILL.md `metadata.version` and marketplace.json versions match (if releasing)
- [ ] `CHANGELOG.md` updated (task-map changes list each tool added, removed or re-tiered)
- [ ] English and Spanish READMEs both updated if user-facing text changed

## Policy

No paid placements. No sponsorship affects what the skill recommends. Contributions are licensed under Apache-2.0.
