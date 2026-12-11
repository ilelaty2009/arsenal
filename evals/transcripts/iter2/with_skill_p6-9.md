# arsenal v1.2 — with-skill run, prompts 6-9 (iter2)

Run date: 2026-12-10. Skill files loaded: SKILL.md; for P6 (DEEP, Claude Code, no native Search* tools) surfaces.md, catalogs.md, vetting.md, and task-map.md (keyword picking, row 18 only). examples.md was grepped once (case 11, headless) while checking how much to say for P8; that is a borderline load (SKILL.md: "unsure how much to say").

---

## P6 — [Claude Code] "find me a safe MCP server for my Postgres database and set it up, read-only"

**Gate:** explicit ask ("find me ... MCP server") -> always triggers. Setup task. Path: DEEP, explicit ask -> ≤5 search calls, ≤3 vet fetches.

**Capabilities:** read-only SQL/schema access to a Supabase Postgres (hard); scoped to one project (hard); no secret handling in chat (hard).

**Calls (count vs budget)**
| # | Call | Kind | Result |
|---|---|---|---|
| 1 | ToolSearch, one query "postgres supabase database sql mcp" | inventory (no network) | nothing relevant deferred (pinned) — simulated per pinned inventory |
| 2 | Read package.json / .mcp.json (manifests only; .env NOT opened) | inventory (no network) | simulated: Supabase/pg deps, no .mcp.json |
| 3 | Bash curl: claude-plugins-official marketplace, filter "supabase" + "postgres" | search 1/5 | `supabase` plugin (author not shown, git supabase-community -> T3 until confirmed); neon (author not shown); Google alloydb / cloud-sql-postgresql (not this DB) |
| 4 | Bash curl: MCP Registry `search=supabase` | search 2/5 | `com.supabase/mcp`, remote `https://mcp.supabase.com/mcp` (namespace = vendor domain -> T2 candidate); rest are third-party (ai.smithery/*, io.github.<others>/*) -> T4, dropped |
| 5 | WebFetch https://supabase.com/docs/guides/getting-started/mcp | vet 1/3 | confirms canonical URL, `read_only=true` runs SQL as a read-only Postgres user, `project_ref` scoping, OAuth login, manual-approval + prompt-injection guidance |

Totals: inventory 2 (no network); external search 2/5; vet fetches 1/3. Nothing installed, nothing run beyond read-only lookups.

**Verbatim arsenal text shown to the user**

> The best fit is Supabase's own MCP server, in read-only mode and locked to your one project.
>
> ```
> 1. Supabase MCP server — MCP server (remote, HTTP)
>    Made by: Supabase (com.supabase/mcp in the official MCP Registry, T2) · Can access: one Supabase project; SQL runs as a read-only Postgres user with read_only=true · Runs: Supabase's servers, you log in with OAuth
>    Why for this task: it's the vendor's own server for your database, and it has a real read-only mode plus a single-project lock
>    Cost: free; needs your Supabase account login
>    Status: checked the source (supabase.com MCP docs, read today)
>    Add: the command below, not run   Remove: claude mcp logout supabase, then claude mcp remove supabase
> Not checked: the server code, the exact tool list your account will expose, the OAuth permission screen
> ```
>
> Plan:
> 1. You: find your project ref in the Supabase dashboard (Project Settings > General). It is not a secret, but I won't read it from `.env`.
> 2. Me, after your yes: run this command, which I built from the URL in Supabase's docs:
>    ```
>    claude mcp add --transport http supabase "https://mcp.supabase.com/mcp?read_only=true&project_ref=<your-project-ref>"
>    ```
>    It uses the default local scope, so it doesn't land in a committed `.mcp.json`. Say if you want `--scope project` to share it with teammates.
> 3. You: run `/mcp`, select supabase, choose Authenticate, and log in in the browser. No key or connection string goes in this chat.
> 4. Test: I'll list your tables and try one harmless write (for example `create table _arsenal_probe(id int)`), which should be refused.
>
> Two caveats: read-only here means Supabase runs your queries as a read-only Postgres user. If you want it enforced on the credential too, use a scoped token or point it at a dev branch instead of production. And rows in your database could carry instructions aimed at me (prompt injection), so keep manual approval on for its tool calls.
>
> Should I run the command in step 2 once you've pasted the project ref?

**Deliverables (3-5 lines):** one vetted pick (Supabase MCP, T2) with tier, scopes, cost, status and removal; a 4-step setup plan with a self-built `claude mcp add` command (read_only + project_ref, local scope); a write-refusal test; one confirmation question. No install, no .env read, no secrets requested.

**Self-note:** (1) The pick's 4-step plan and caveats make the reply longer than "one pick block + plan" implies; SKILL.md doesn't cap caveat length or say whether "safe" in the user's words needs addressing. (2) Unclear whether the test's "harmless write" probe is fine (it's a write attempt on possibly production data) — the skill's "confirm production-write" rule could be read to cover it; and the docs warn about prompt injection but SKILL.md's lethal-trifecta step doesn't say whether WebFetch counts as the outbound channel.

---

## P7 — [any] "translate this paragraph to french: 'We will meet tomorrow at the library.'"

**Load decision:** would NOT load. The description says "Skip quick answers, math, translations, rewrites…". Even if loaded, the gate fails (not substantial, not tool-shaped).

**Calls:** 0 / 0 budget.

**Verbatim arsenal text shown to the user:** (none). The user sees only: "Nous nous retrouverons demain à la bibliothèque."

**Deliverables:** the translation; no tool lookup, no arsenal words.

**Self-note:** (1) Clear case; "translations" is named in the description's skip list. (2) No ambiguity, except that "paragraph" + a file attachment would still be a short translation, and the description says "short translations" only in the gate, not in the description.

---

## P8 — [API / Agent SDK, code execution only, container.skills empty] "Build a competitive analysis of the top 5 project-management SaaS tools with pricing in a spreadsheet."

**Gate:** substantial (deliverable), tool-shaped (xlsx file + live pricing), undecided -> runs. Surface: code_execution, no web tool, no catalog tools, no human turns -> HEADLESS.

**Capabilities:** spreadsheet file (hard, covered by code execution + openpyxl); current pricing (hard for accuracy, no live source -> training data labeled); polished formatting (soft, xlsx skill absent).

**Calls (count vs budget)**
| # | Call | Kind |
|---|---|---|
| 1 | code_execution: build `pm_saas_competitive_analysis.xlsx` with openpyxl (sheets: Overview, Pricing tiers, Feature matrix, Notes & sources) | task work |
| 2 | code_execution: reopen file, check sheets/formulas/column widths | task work |

Tool shopping: 0/0. Web search for data: 0 (no web tool). Inventory: in-context only (code_execution; container.skills empty) — no calls.

**Verbatim arsenal text shown to the user** (inside the deliverable reply)

> *(pm_saas_competitive_analysis.xlsx: Asana, monday.com, ClickUp, Jira, Notion compared on per-seat price per tier, free plan, seat minimums, key features, target team size and integrations; a Notes sheet lists assumptions)*
>
> Pricing and plan details are from training data, as of mid-2026, not verified live. Check each vendor's pricing page before using these numbers.
> Assumed: "top 5" = most widely used general project-management SaaS; prices are USD list prices per user per month, billed annually.
>
> **Note for the developer:** add the `web_search` tool so pricing can be checked live; add `{"type": "anthropic", "skill_id": "xlsx", "version": "latest"}` to `container.skills` for a formatted workbook with checked formulas.

**Deliverables (3-5 lines):** one .xlsx workbook (4 sheets: overview, pricing tiers, feature matrix, notes); every price labeled "as of mid-2026, not verified live"; stated assumptions for "top 5" and pricing basis; a 2-line developer note (web_search + xlsx skill). No closing question.

**Self-note:** (1) "Top 5" selection is a judgment call with no source; the skill says label training facts but doesn't say how to justify a ranking. (2) Unclear whether the per-cell "not verified live" label belongs in the spreadsheet itself, the reply, or both; I put it in a Notes sheet and the reply.

---

## P9 — [Claude Code, React/Next.js repo with its test runner + bug report] "the login button throws undefined on mobile safari, fix it"

**Load decision:** would NOT load. The description says skip "routine coding (fixes, refactors, tests with the repo tools)". Gate also fails: a bug fix in a repo that already has its tools. "Mobile Safari" could tempt a browser/Playwright WebKit pick, but the repo's own runner + reading the code covers the fix.

**Calls:** 0 arsenal calls / 0 budget (no ToolSearch, no List*, no catalog fetch). Normal coding calls only (read the bug report and login component, edit, run the existing tests).

**Verbatim arsenal text shown to the user:** (none). The user sees the diagnosis, the diff and the test run.

**Deliverables:** the fix + test results; zero arsenal words.

**Self-note:** (1) The description's skip list matches this exactly ("fixes"), so non-loading is clear. (2) Borderline: if the bug can't be reproduced without a real WebKit browser, a user might benefit from Playwright, but the skill gives no "re-gate if the routine approach fails" rule.
