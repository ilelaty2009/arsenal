# Changelog

All notable changes to this project are documented here. Format: [Keep a Changelog](https://keepachangelog.com/en/1.1.0/). Versioning: [SemVer](https://semver.org/).

- **MAJOR**: behavior users would notice (trigger rules, install policy, output shape).
- **MINOR**: a new surface or workflow step.
- **PATCH**: task-map and catalog refreshes, wording fixes.

Task-map changes list every tool added, removed or re-tiered, so you can audit why a recommendation changed.

## [1.5.0] - 2026-12-22

Tuned for Claude Opus 5.6 and Sonnet 5.6. Two rounds of fixes, each scored by five judge agents that read the text and walked through scenarios; no live runs, and the published benchmark below still refers to v1.3.

### Changed
- Options: back to at most 3 picks, and one unprompted. Search stops at the first T0-T2 option that fits, except when the user asks for "the best" or a comparison (then at least 2 are checked).
- Recurring jobs: existing scheduled tasks are checked first, so a duplicate isn't created. A direct request that says how often counts as the yes; a wish, a missing value, or a run that would message anyone, post, pay or change something still asks first.
- Finish first: a pending approval blocks only the step that needs it.
- Owned tools: build in the native format and name the connected alternative in one line, unless the content already lives in that app.
- Unattended scheduled runs count as headless: no tool shopping, no closing question or card.
- Search budget for hard gaps has a single limit per case. Product names are allowed in searches; people, companies, clients and file contents are not.
- Install paths: the Plugins page (claude.ai/plugins) replaced Customize.

### Added
- Native artifact types (Docs, Sheets, Slides, Design, Data, Whiteboard, 3D Builds) and a task-map row for 3D models.

### Removed
- The Traps table (every row repeated a rule stated elsewhere).

## [1.3.1] - 2026-12-10

Wording fixes and packaging from the iteration-3 judge reports ([`evals/results.md`](evals/results.md)). Made after iteration 3 was judged; not re-judged. No change to what arsenal decides beyond the clarifications listed.

### Changed
- `SKILL.md`: budget counting spelled out (one fetch filtered by several keywords counts once; List*, ToolSearch and Suggest* cards don't count); a soft gap is something the owned tool can't do at all, not a nicer version of what it does; every scheduled or posted time states its time zone; a deliverable headed outside Claude names its export format (investor deck → PDF or PPTX); a hard-gap reply may carry a "Not checked:" line; recurring jobs show the final prompt after the user answers and label values known only from general knowledge as unverified.
- `SKILL.md`: body trimmed from about 1,920 to about 1,610 words with no rule removed. The pick-block template, setup plan, recurring-job steps, upgrade line and headless note moved to the new `references/output.md`; §6 keeps one line per case stating the rule.
- `references/examples.md`: unlabeled directory connectors use one wording everywhere ("in Anthropic's connector directory, made by <vendor>", cases 5, 7, 8); hard-gap cases 7 and 8 show a "Not checked:" line; case 9 notes how a filtered fetch is counted; case 11 states the time zone, labels general-knowledge values and shows the final prompt after the answer.
- `references/catalogs.md`: budget line matches SKILL.md's counting rule. `references/task-map.md`: rows 3 (export format), 24 (time zone of a scheduled post) and 27 (time zone, no placeholder, final prompt shown) aligned.
- `references/surfaces.md`: `claude mcp logout` now cites the Claude Code CLI reference (https://code.claude.com/docs/en/cli-reference) and `claude mcp remove` the MCP page; `references/vetting.md` describes logout as clearing stored OAuth credentials, as the CLI reference does.
- READMEs: Benchmark headlines iteration 3 (23 / 24 / 24); the excerpt is now the v1.3 run of prompt 6 (features-scoped command, `SHOW transaction_read_only`, no test write), and the "changed since this run" note is gone.
- `.claude-plugin/marketplace.json`: version 1.3.1.

### Added
- `references/output.md`: output templates (owned-tool line, soft-gap upgrade, hard gap, pick block, setup plan, recurring job, headless note), loaded only when writing one of them.
- `evals/transcripts/iter3/` (v1.3 runs of prompts 1, 3, 4 and 6, 3 judge reports) and iteration-3 sections in `evals/results.md`.
- `.gitignore` (`__pycache__/`, `*.pyc`, `.DS_Store`, `*.skill`, `*.zip`, `dist/`).

### Removed
- `tools/__pycache__/` (build artifact).

## [1.3.0] - 2026-12-10

Fixes from the iteration-2 judge reports ([`evals/results.md`](evals/results.md)).

### Changed
- `SKILL.md`: the setup test never writes (a read, `SHOW transaction_read_only`, a SELECT); rule 9 adds "a test write is a production write"; stored scheduled-task prompts never contain a placeholder (fill from today's run or one question); apply every scope-narrowing option a pick's docs offer; a weak owned tool (guessing due dates from emails) doesn't cover a hard capability, so check ListConnectors or run one native search; Suggest* card calls after a search don't count against the budget; a page on the vendor's own domain that documents the tool confirms T2.
- `references/vetting.md`: T2 definition and "what a fetch confirms" now match `catalogs.md`, so an unlabeled directory connector is T3 until a vendor-domain page or a labeled catalog page confirms it; new "Setting up the pick" block (scope narrowing, non-mutating tests) and hard rule 11; the lethal-trifecta check names what counts as a way out.
- `references/catalogs.md`: unlabeled-directory and vendor-docs rows reconciled with `vetting.md`; budget line says card calls don't count.
- `references/examples.md`: new case 8 (Linear with only Gmail connected: email guesses don't count, one native search, card); the Sentry setup case now picks Sentry's project-scoped remote server, tests with a listing that changes nothing, and states that no read-only mode is documented; the recurring case says nothing is stored unfilled. Now 12 cases.
- `references/task-map.md`: Supabase row adds `features=database,docs` and a non-mutating test; Sentry row adds the project-scoped server URL; Supabase source unified on `https://supabase.com/docs/guides/ai-tools/mcp` (the old `/getting-started/mcp` URL redirects there).
- READMEs: Benchmark headlines iteration 2 (21 / 22 / 23) next to iteration 1 (19 / 19 / 21); the excerpt is now the v1.2 run of prompt 6, verbatim, with a note on what v1.3 changed in its test step; the API install row says arsenal takes 1 of the 20 `container.skills` slots; "never test a setup by writing".
- `.claude-plugin/marketplace.json`: version 1.3.0.

### Added
- `evals/transcripts/iter2/` (v1.2 runs of all 9 prompts, 3 judge reports) and an iteration-2 section in `evals/results.md`.
- `tools/check_freshness.py`: lists dated API identifiers found in the references (for example `mcp-client-2025-11-20`, `tool_search_tool_bm25_20251119`) as "re-check" items.

## [1.2.0] - 2026-12-10

### Changed
- `SKILL.md`: description shortened (no longer at the 1,024-char limit) and given a routine-coding exclusion (fixes, refactors, tests with the repo's own tools); the gate says the same in the body.
- `SKILL.md`: rule 2 now allows running only a command Claude built itself from a vetted canonical name, shown verbatim, after a yes for that exact command; commands copied from fetched text are never run. Rule 3: inventory never opens `.env`, key or credential files.
- `SKILL.md`: one combined ToolSearch query instead of one per capability; "Choosing between owned tools" (a connected app is offered before the work, not as an upgrade after; prefer Research for multi-source research when visible); budgets in one Path table with a HEADLESS row; connectors found through SearchMcpRegistry are "in Anthropic's connector directory, made by <vendor>", never "reviewed by Anthropic" unless a label says so. Body condensed.
- `references/surfaces.md`, `vetting.md` (hard rules 2-3, tier wording, unlabeled directory hits), `catalogs.md` (unlabeled directory row, budgets point to SKILL.md) and `examples.md` aligned with the above. examples.md: removed "Verified"/"reviewed by Anthropic" claims the tool output didn't show; the setup example shows the exact command it would run; new silent routine-coding case (now 11 cases).
- `.claude-plugin/marketplace.json`: version 1.2.0; `OWNER` placeholders replaced with `ilelaty2009` everywhere.
- READMEs: dead links removed, a real before/after excerpt from the simulated eval run (prompt 6), Benchmark section summarizing `evals/results.md`, sources for the comparison table.

### Added
- `evals/results.md` (iteration 1 method, per-prompt table, judge scores, limitations) and `evals/transcripts/iter1/` (baseline, with-skill runs, 3 judge reports).
- Eval prompt 9: a routine Claude Code bug fix that should not trigger.
- `validate.yml`: checks that `.claude-plugin/marketplace.json` versions equal SKILL.md `metadata.version`.

## [1.1.0] - 2026-12-10

### Changed
- `SKILL.md`: fast path may spend at most 1 native Search* call after the work to back a single soft-gap card (removes the "fast + 0 calls + card" contradiction); project files count as inventory in a code project; recurring jobs turn a vague time into a concrete one and spell out filters in the stored prompt; a result with no author, publisher or label gets the lower tier.
- `references/examples.md`: rewritten as 10 new illustrative calibration cases on tasks that differ from the eval prompts (2 silent, 3 fast incl. one soft-gap card and one omitted "Using…" line, 2 deep incl. a rejected T4, setup, recurring, headless), so evals stay uncontaminated.
- `references/vetting.md`: default vet source (vendor docs or catalog entry page); a search result with no author, publisher or verified label gets the lower tier until one fetch confirms; T0/T1 wording aligned with SKILL.md.
- `references/catalogs.md`, `surfaces.md`, `task-map.md` row 27 and both READMEs aligned with SKILL.md v1.1 (fast-path soft-gap rule, budgets, recurring-job time and filters, "how it works").

## [1.0.0] - 2026-12-09

### Added
- `skills/arsenal/SKILL.md`: gate, capability split, inventory-first fast path, deep-path search in trust order, gated lexicographic ranking with an incumbency rule, vetting pointer, act rules, audience-dependent output, traps table. Six spec frontmatter keys only.
- `references/surfaces.md`: surface fingerprints, native features, install handoff and removal for claude.ai, Cowork, Claude Code (local and cloud), the API and the Agent SDK; surface filter for picks.
- `references/catalogs.md`: source → tier table, endpoints in trust order (Anthropic marketplaces, official MCP Registry, optional long tail), three copy-ready fetch lines, non-keyless and retired endpoints.
- `references/vetting.md`: tiers T0-T4 with footnotes, the 4-question check, verdict rules, red-flag patterns, hard rules, status phrases, removal per kind.
- `references/task-map.md`: 34 seed rows with native-first paths, canonical names, gotchas and vendor-domain sources (verified 2026-12-09).
- `references/examples.md`: calibration transcripts for the 8 eval prompts plus 2 borderline cases.
- `.claude-plugin/marketplace.json` so the repo works as a `/plugin` marketplace.
- Repo maintenance (not shipped in the skill): `tools/check_freshness.py`, `validate.yml` and `freshness.yml` workflows.
- README in English and Spanish, Apache-2.0 license, contributing and security policies.
