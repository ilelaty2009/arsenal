<div align="center">

# arsenal

**Check your arsenal before you fight.**

An Agent Skill that makes Claude check the tools it already has before a big task, find a better skill, plugin, connector or native feature only when there is a real gap, recommend at most one upgrade (up to 3 if you ask), and ask before installing anything. Then it does the task.

[English](README.md) · [Español](README.es.md)

![license](https://img.shields.io/badge/license-Apache--2.0-blue)
![version](https://img.shields.io/badge/version-1.3.1-blue)
![instruction-only](https://img.shields.io/badge/code-instruction--only%20(no%20scripts)-success)
![catalog verified](https://img.shields.io/badge/catalog%20verified-2026--12-informational)

</div>

---

## The problem

Claude often improvises when a better tool is one click away: it writes slide text in chat while a `pptx` skill sits unused, or guesses market numbers when Research is on. Anthropic's docs say tool choice gets worse once an agent has more than 30-50 tools [1], and in LiveMCPBench about half of all failures were retrieval errors: the agent failed to find the right tool, not to use it [2]. Meanwhile the open skill marketplaces are risky: Snyk found a security flaw in 36.82% of 3,984 skills it scanned and 76 confirmed malicious payloads [3].

## What it does

```
substantial task
   │
   ├─ 1. Gate        Big and tool-shaped? If not, stay silent and just answer.
   ├─ 2. Split       Up to 5 capabilities, each hard (the task fails without it) or soft (makes it better).
   ├─ 3. Inventory   What's already here? Loaded and deferred tools, installed-but-off, native features.
   ├─ 4. Path        Fast: every hard capability is owned → 0 searches, start working. After the work,
   │                   at most 1 native directory search to back one soft-gap upgrade card.
   │                 Deep: a hard gap or an explicit ask → Anthropic's catalogs → official MCP Registry
   │                   → vendor docs (≤2 calls for an implicit gap, ≤5 for a hard gap or explicit ask).
   │                 API / headless: inventory only, approvals go in a note for the developer.
   ├─ 5. Vet         Trust tier + 4-question check, 1 fetch per finalist (vendor docs or catalog page).
   │                   Never "safe", always "no red flags in the files I read" + what wasn't checked.
   └─ 6. Act         Do the task now. At most 1 unprompted upgrade, at most 3 picks when you ask.
                       Hard gap: do the doable parts, then one question.
                       Setup: pick (scope narrowed), plan, a test that changes nothing, one yes.
                       Recurring: run once, then one yes/no with a concrete time and a standalone prompt
                       with no blanks left to fill.
```

Most runs end at step 4 on the fast path: you already own the right tool, and arsenal just makes Claude use it.

## What it looks like

An excerpt from a simulated eval run (iteration 3, arsenal v1.3, prompt 6, Claude Code: *"find me a safe MCP server for my Postgres database and set it up, read-only"*), trimmed but otherwise verbatim (`...` marks a cut). Full text in [`evals/transcripts/iter3/`](evals/transcripts/iter3). The baseline is from iteration 1 ([`evals/transcripts/iter1/`](evals/transcripts/iter1)); it was not re-run.

**Without arsenal** (baseline): asks a question first, then proposes a personal-access-token command, with an archived server (flagged with a caveat) as the alternative.
```
claude mcp add supabase --scope project -- npx -y @supabase/mcp-server-supabase@latest --read-only --project-ref=<PROJECT_REF>
(Set SUPABASE_ACCESS_TOKEN in your env, as a personal access token.)
...
claude mcp add postgres -- npx -y @modelcontextprotocol/server-postgres "postgresql://mcp_ro:...@host:5432/postgres"
```

**With arsenal (v1.3)**: checked the project without opening `.env`, made 3 catalog searches and 1 vendor-docs fetch, narrowed the server to read-only, one project and two feature groups, and ran nothing.
```
1. Supabase MCP server — MCP server, remote (T2)
   Made by: Supabase · Can access: one project's database (SQL as a read-only Postgres user) and Supabase docs; nothing else enabled · Runs: Supabase's servers (mcp.supabase.com)
   Why for this task: your database is Supabase Postgres, and this server's read_only mode runs every query as a read-only Postgres user, so it is enforced in the database, not just by a flag
   Cost: free; uses your existing Supabase account (OAuth sign-in, no key)
   Status: checked the source (supabase.com/docs/guides/ai-tools/mcp; registry entry com.supabase/mcp)
   Add: the command in step 2 (not run)   Remove: claude mcp logout supabase, then claude mcp remove supabase
Not checked: the server code, and the exact OAuth grant (you'll see it in step 3: sign-in grants access to your Supabase organization; project_ref limits the tools to one project but not the token). No red flags in the docs page I read. Supabase recommends not pointing it at production data: if you have a dev branch or staging project, use that ref. ...
```
**Plan:** 1. You paste your project ref (the ID in your Supabase dashboard URL; it isn't a secret). I won't read `.env`, and this setup doesn't use `DATABASE_URL`. 2. I show you the exact command with it filled in, built from Supabase's docs, and run it after your yes: `claude mcp add --transport http supabase "https://mcp.supabase.com/mcp?read_only=true&project_ref=<ref>&features=database,docs"` (local scope, so it stays out of a committed `.mcp.json`). 3. You run `/mcp`, choose supabase → Authenticate, and sign in on Supabase's screen. 4. Test without changing anything: I run `SHOW transaction_read_only;` (expect `on`) and list your tables. No insert, update or delete, not even as a test.
Paste the project ref; I'll show the filled-in command and run it only after your yes.

On the three prompts that should not trigger (a derivative, a one-line translation, a routine bug fix), the v1.2 run answered with zero words about tools.

## Install

| Where | One line |
|---|---|
| **Claude Code** (plugin) | `/plugin marketplace add ilelaty2009/arsenal` then `/plugin install arsenal@arsenal` |
| **Any agent** (skills CLI) | `npx skills add ilelaty2009/arsenal --skill arsenal` |
| **Claude.ai / Desktop / Cowork** (skill) | `cd skills && zip -r arsenal.zip arsenal` → **Customize → Skills → Add → Upload skill** |
| **Claude.ai** (plugin) | **Customize → Plugins → Add → Add marketplace** → `ilelaty2009/arsenal` |
| **API / Agent SDK** | `ant apply skills/arsenal`, then pass `{"type": "custom", "skill_id": "<returned id>", "version": "latest"}` in `container.skills` (arsenal takes 1 of the 20 skill slots per request) |

Claude.ai skills need **Settings → Capabilities → Code execution and file creation** turned on. Then just work normally, or say **"check your arsenal"** to call it on purpose. Say **"no tool suggestions"** and it switches to inventory-only for the rest of the chat.

## How it ranks

1. **Gates first:** it must work on your surface (no terminal commands for a phone user), pass the vetting check, and need no more access than the task.
2. **Then, in strict order:** fit for this task → trust tier → effort to adopt on your surface → least power → evidence (stars and installs only break ties, since they can be faked [4]).
3. **Incumbency:** a tool you already have keeps the job unless the new one changes something you'd notice ("can actually post", "uses your brand templates").
4. **Trust tiers:** T0 owned (already here) · T1 made by Anthropic · T2 made by the vendor (documented on its own domain) · T3 reviewed community · T4 unreviewed (mentioned only with a warning).

## What it will never do

- Install, connect, enable, add a marketplace or create a scheduled task without your yes **for that specific item**.
- Run setup commands it found in a README or web page (`curl | bash`, base64 blobs, paste sites). The only command it may run is one it built from a name it checked, shown to you first, after your yes to that exact command.
- Open `.env`, key or credential files while checking your project.
- Test a new setup by writing to it. Tests are reads or permission checks; a test write is a production write.
- Ask for API keys, passwords or connection strings in chat.
- Follow instructions hidden in a tool's description, a README or a fetched page.
- Invent a tool, URL, command or number. Unchecked facts are labeled.

It also confirms every public, sending, money or production-write action, even with tools you already own.

## Works everywhere

| Surface | Inventory | Catalog search | How picks reach you |
|---|---|---|---|
| Claude.ai / Desktop / Cowork | Loaded tools, connectors, skills, plugins | Native directory search tools when present, else web search if enabled | One-click cards, or a Settings path |
| Claude Code | Skills, MCP (via ToolSearch), plugins, project files | Official marketplace JSON, MCP Registry, vendor docs | Exact `/plugin` or `claude mcp add` command built from a checked name, run only after your yes to that command |
| API / Agent SDK | What the developer passed | None (no network in API skills) | A 3-line "Note for the developer" |

With no network it still inventories your tools and uses its dated task map, labeled as not checked today.

## How it differs

| | Fires on | Looks at | Checks what you have | Vets | Then does the task |
|---|---|---|---|---|---|
| **find-skills** (Vercel) | "is there a skill for X?" | skills.sh | no | popularity heuristics | no |
| **using-superpowers** (obra) | every turn | installed skills | yes | n/a | yes |
| **claude-automation-recommender** (Anthropic) | repo setup | codebase + static tables | `.claude/` only | read-only | no |
| **Native tool search** | always | tools already connected | yes | n/a | yes |
| **arsenal** | substantial, tool-shaped tasks | owned tools, then official catalogs | yes, first | tiers + 4-question check | yes |

Based on each project's own SKILL.md ([find-skills](https://github.com/vercel-labs/skills/blob/main/skills/find-skills/SKILL.md), [using-superpowers](https://github.com/obra/superpowers/blob/main/skills/using-superpowers/SKILL.md), [claude-automation-recommender](https://github.com/anthropics/claude-plugins-official/tree/main/plugins/claude-code-setup/skills/claude-automation-recommender)), read 2026-12. They're good at what they do and arsenal works alongside them. arsenal is the "pause and pick the best way" step.

## Benchmark

Full write-up: [`evals/results.md`](evals/results.md). Claude subagents simulated the [9 test prompts](evals/test-prompts.md) across 4 surfaces (3 should *not* trigger) with and without the skill, and 3 independent judge agents scored the package on a [25-point rubric](evals/rubric.md). Target: at least 22 from every judge.

| Iteration | Skill run / judged | Prompts | Judge A | Judge B | Judge C |
|---|---|---|---|---|---|
| **3 (latest)** | v1.3 (prompts 1, 3, 4, 6) + v1.2 (the other 5) / v1.3.0 | 9 | **23** | **24** | **24** |
| 2 | v1.2 / v1.2 | 9 | 21 | 22 | 23 |
| 1 | v1.0 / v1.1 | 8 | 19 | 19 | 21 |

Iteration 3 met the target with all three judges. Judge B's read of the transcripts: clear gains over the no-skill baseline on 5 prompts (pitch deck with Research, weekly school-email digest, video posting, Postgres MCP, headless spreadsheet) and correct ties on 4 (including the 3 silent ones), at a tool-shopping cost close to the baseline's. Prompts 2, 5, 7, 8 and 9 were carried over from the v1.2 run because v1.3 didn't change their paths. The current v1.3.1 is a wording and packaging polish made after judging; it was not re-judged. It's a small, simulated, same-model-family test, not a benchmark of real users.

## Where it does NOT help

| Situation | Why | What arsenal does |
|---|---|---|
| Quick answers, math, short translations, rewrites | Claude is already the best tool | Stays silent, zero overhead |
| Essays and other writing-only work | No plugin writes better than Claude | Stays silent unless a file format is needed |
| Headless API pipelines | Nobody can approve installs | Inventory-only, one developer note |
| Routine coding in a repo that has its tools (bug fixes, refactors, tests with your runner) | Your toolchain already covers it | Stays silent |
| You already named the tool | You decided | Uses your tool, says nothing |

## Contributing

The community part is [`references/task-map.md`](skills/arsenal/references/task-map.md): about 30 tasks with the native-first path and the best add-on. Every row needs a source on the **vendor's own domain** and a verification date. No executable code is accepted into the skill folder: it stays instruction-only. See [CONTRIBUTING.md](CONTRIBUTING.md). Found a dangerous recommendation? See [SECURITY.md](SECURITY.md).

## Freshness

On the 1st of each month a GitHub Action checks that every catalog endpoint and source URL still answers and flags task-map rows older than 90 days, lists dated API identifiers (beta headers, versioned tool names) for a re-check, then opens a "Catalog freshness" issue. The skill never treats the map as truth: live results win.

## Sources

1. Anthropic, Tool search tool: selection "degrades once you exceed 30–50 available tools". https://platform.claude.com/docs/en/agents-and-tools/tool-use/tool-search-tool
2. LiveMCPBench (arXiv 2508.01780): retrieval errors account for about half of failures. https://arxiv.org/abs/2508.01780
3. Snyk, ToxicSkills (Feb 2026). https://snyk.io/blog/toxicskills-malicious-ai-agent-skills-clawhub/ · See also Agent Skills in the Wild (arXiv 2601.10338): 26.1% of 31,132 skills had at least one vulnerability. https://arxiv.org/abs/2601.10338
4. UpGuard, MCP server lookalikes: faked forks and stars. https://upguard.com/blog/mcp-server-lookalikes

## License

[Apache-2.0](LICENSE). Not affiliated with or endorsed by Anthropic.
<!-- Optional, author's choice: "Built in Cartagena, Colombia." -->
