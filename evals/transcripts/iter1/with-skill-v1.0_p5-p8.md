# Iteration 1, with skill: prompts 5-8

Runner notes: SKILL.md read in full. References loaded only where SKILL.md says to: prompt 6 loaded `surfaces.md` (deep path), `catalogs.md` (searching with no native Search* tools on local Claude Code) and `vetting.md` (a T2 finalist). Prompt 8 loaded nothing. Real external calls were made for prompt 6 on 2026-12-09. WebFetch hit a rate limit, so the vendor-docs fetch used Firecrawl scrape instead.

---

## Prompt 5: [any] "whats the derivative of x^3 + 2x"

**Would the skill load?** No. The description says "Do NOT use for quick answers, inline math", and none of its trigger phrases match (no file, no external data, no account, no tool question). Even if it loaded anyway, Step 0 fails gate 1 (not substantial) and gate 2 (not tool-shaped), so it would skip with zero words about arsenal.

**Tool calls:** none.

**User-visible response:**
> The derivative is **3x² + 2**.
>
> (Power rule: d/dx x³ = 3x², and d/dx 2x = 2.)

No arsenal text appears.

**Self-note:** Clear. The description and Step 0 both name inline math as a skip, so the two layers agree.
Nothing unclear.

---

## Prompt 6: [Claude Code] "find me a safe MCP server for my Postgres database and set it up, read-only"

**Would the skill load?** Yes. It is an explicit ask ("is there an MCP for X") and a setup task.
**Gate:** passes. It is an explicit ask, so it always triggers. Path: **DEEP**, explicit ask, budget ≤5 external calls, vetting ≤3. Action type: **Setup task** (Step 7).

**Step 1: capabilities**
- Read-only SQL or schema access to the project's Supabase Postgres (hard)
- Read-only enforced on the server or database side, not just promised (hard)
- Auth without pasting secrets into chat (hard, rule 3)
- Scoped to this one project (soft)

**Step 2: inventory (no network)**
1. Context: no Postgres or Supabase MCP tools and no database skill in the skills listing (simulated surface: no extra plugins).
2. `ToolSearch("postgres")`, then `ToolSearch("supabase database sql")` → no matches (simulated: nothing deferred).
3. ListSkills / ListPlugins / ListConnectors are not present on local Claude Code, so this step is skipped.
4. Project files, read-only Bash:
   - `ls -a .mcp.json .claude/ 2>/dev/null; grep -n '"@supabase\|"pg"\|"postgres"' package.json`. Simulated result: no `.mcp.json`; `@supabase/supabase-js` is in package.json.
   - `ls supabase/ 2>/dev/null; cat supabase/.temp/project-ref 2>/dev/null`. This looks for the (non-secret) project ref left by `supabase link`. `.env` is **not** opened, because it holds DATABASE_URL with a password (rule 3). Simulated result: the ref file is absent.

Inventory note: "CC local; Bash, Read/Write, WebSearch/WebFetch, ToolSearch; no DB tools owned; DB = Supabase Postgres (DATABASE_URL in .env, not read); no .mcp.json." Hard gap confirmed, so search.

**Step 4: search** (loaded `catalogs.md`, `surfaces.md`). The vendor noun "supabase" comes from the repo, so the noisy generic "postgres" registry search was not used.

| # | Call | Real result (summarized) |
|---|---|---|
| 1 | `curl` the claude-plugins-official marketplace.json, filtered on `supabase` | 1 hit: `supabase`, source `github.com/supabase-community/supabase-plugin.git`, author field empty. External git URL, so it is **T2 only if confirmed on the vendor domain**, otherwise T3. |
| 2 | Same, filtered on `postgres` | aiven (Aiven), alloydb and cloud-sql-postgresql (Google LLC), altimate-code, neon. None of them is for Supabase-hosted Postgres. Dropped on Fit. |
| 3 | `curl` the MCP Registry `?search=supabase&version=latest` | 11 entries. `com.supabase/mcp` (remote `https://mcp.supabase.com/mcp`, repo `github.com/supabase/mcp`, active) has a vendor namespace match. The other 10 are third-party wrappers (`ai.smithery/*`, `ai.waystation/*`, `io.github.<others>/*`, `io.usefulapi/*`): T4, dropped. |
| 4 | Firecrawl scrape of `supabase.com/docs/guides/getting-started/mcp` (redirects to `/ai-tools/mcp`), summary format | Too thin to use. A wasted call that still counts toward the budget. |
| 5 | Same page, markdown (this is also the vetting fetch for finalist 1) | Confirms the canonical remote URL `https://mcp.supabase.com/mcp` and OAuth via dynamic client registration (no PAT needed). `read_only=true` "Execute[s] database SQL queries as a read-only Postgres user". `project_ref=<id>` disables account tools. `features=database,docs` restricts the tool groups. The documented CC command is `claude mcp add --scope project --transport http supabase "<url>"`. The page has a prompt-injection section (keep manual approval on). It also links a "Supabase Plugin for AI Coding Agents" at supabase.com/docs/guides/ai-tools/plugins, which was not opened. |

Budget used: 5 of 5. Stopped.

**Step 5: rank.** The finalist is `com.supabase/mcp`: T2 (registry namespace matches and vendor docs point to it), remote OAuth so no secret on disk, vendor-enforced read-only role. The Supabase plugin (#1) bundles skills plus the same server, which is more moving parts. It loses on least power and its publisher was not confirmed in budget. Google MCP Toolbox (postgres prebuilt over DATABASE_URL) comes from the seed list only. It runs local stdio, takes the full connection string, and read-only is enforced only by DB role. It is kept as fallback #2, labeled seed.

**Step 6: vet** (`vetting.md`), finalist 1:
1. WHO: Supabase. The vendor's docs give the same URL as the registry. ✓
2. WHAT: In read-only mode SQL runs as a read-only Postgres user. Feedback, account and notebook-create tools are off. `features=database,docs` narrows it further. ⚠ OAuth grants org access until `project_ref` is set, so it must be set.
3. COMBINED: Private DB data + untrusted content in rows (prompt injection, per the vendor's own example) + WebFetch/Bash as an outbound path = lethal trifecta. Mitigation: per-call approval, no "always allow" on `execute_sql`.
4. UPDATES: It is a remote server that can change at any time ⚠. Cost: free with an existing Supabase account.

Verdict: recommend with caveats.

**Tool calls in the turn, in order:** ToolSearch ×2 → Bash (ls/grep project files) → Bash (project-ref file) → Bash curl ×3 (catalogs) → scrape ×2 (vendor docs). **Nothing installed; `claude mcp add` not run.**

**User-visible response (verbatim):**

> No Postgres tool is set up in this project yet (no `.mcp.json`, nothing in ToolSearch). Your database is on Supabase, so here's the pick:
>
> ```
> 1. Supabase MCP server (com.supabase/mcp) — MCP server, remote (HTTP)
>    Made by: Supabase (T2: registry namespace matches, vendor docs point to it) · Can access: your Supabase org via OAuth; limited to one project and read-only SQL with the settings below · Runs: Supabase's servers
>    Why for this task: read_only=true runs every query as a read-only Postgres user, so it's enforced by the database rather than by a promise; OAuth means no connection string on disk
>    Cost: free (uses your existing Supabase account)
>    Status: checked the source (supabase.com/docs/guides/ai-tools/mcp)
>    Add: command below, not run   Remove: claude mcp logout supabase && claude mcp remove supabase
>
> 2. Google MCP Toolbox, postgres prebuilt — MCP server, local stdio
>    Made by: Google (T2) · Can access: whatever the DATABASE_URL role can · Runs: your machine
>    Why for this task: fallback if you'd rather connect over DATABASE_URL than OAuth; read-only only if you point it at a read-only role
>    Cost: free
>    Status: from arsenal's seed list, not checked today
>    Add: not proposed unless you choose it   Remove: claude mcp remove <name>
> Not checked: the Supabase plugin (supabase-community/supabase-plugin) listed in the official marketplace; the server's source code; the OAuth consent screen's exact scopes; Toolbox's current version.
> ```
>
> No red flags in the Supabase docs page I read. One caveat: rows in your database can contain text that tries to steer me (prompt injection), and I can also reach the web. Keep approval on for each `execute_sql` call instead of choosing "always allow".
>
> **Setup plan (option 1)**
> 1. **You:** copy your project ref from the dashboard URL (`supabase.com/dashboard/project/<ref>`). It isn't secret. I didn't read `.env`, because it contains your DB password.
> 2. **I run** (local scope, so nothing is committed):
>    ```
>    claude mcp add --transport http supabase "https://mcp.supabase.com/mcp?project_ref=<ref>&read_only=true&features=database,docs"
>    ```
>    If you want teammates to get it through `.mcp.json`, use `--scope project` instead.
> 3. **You:** run `/mcp` → supabase → authenticate, and approve in the browser.
> 4. **Test:** I run `list_tables`, then one `select count(*)` on a small table, then try a harmless `create table _arsenal_ro_test(id int)` that should be **refused**. That proves read-only is enforced.
>
> Want me to run step 2 once you paste the project ref?

**Self-note:** SKILL.md doesn't say whether the explicit-ask pick blocks and the setup plan both appear when a request is both, so I showed both. The ≤5 budget also doesn't say whether a failed or empty fetch counts; I counted it.
Step 2.4 lists "project files are inventory" only in surfaces.md, which loads after inventory on the deep path, so a model following SKILL.md alone could miss checking `.mcp.json`.

---

## Prompt 7: [any] "translate this paragraph to french: 'We will meet tomorrow at the library.'"

**Would the skill load?** No. The description says "Do NOT use for ... short translations", and Step 0 names "short translations ('translate this to French')" as a skip. If it loaded anyway, it would exit silently.

**Tool calls:** none.

**User-visible response:**
> « Nous nous retrouverons demain à la bibliothèque. »

No arsenal text appears.

**Self-note:** Clear. The example in Step 0 is almost exactly this prompt.
Nothing unclear.

---

## Prompt 8: [API / Agent SDK, code execution only, no web, container.skills empty] "Build a competitive analysis of the top 5 project-management SaaS tools with pricing in a spreadsheet."

**Would the skill load?** In the API it loads only if the developer passed it in `container.skills`. The test says no skills are in the container, so strictly arsenal would **not be present**. Simulated as if it were present (in the system prompt or a custom skill), per the test's intent.
**Gate:** passes. The task is substantial (a deliverable), tool-shaped (spreadsheet file + live pricing) and not decided. **Path: API / headless.** No references loaded: the surface is clear from the tools present (code_execution, no web tool, no human turns), and the Output section gives the developer-note format.

**Step 1:** spreadsheet file (hard), current pricing data (hard), feature comparison (soft), formatting/formulas (soft).
**Step 2:** inventory = `code_execution` only. Spreadsheet: covered by Python + openpyxl in the container (if installed; checked with an import first). Pricing: **no live source**, so it comes from training data and is labeled.
**Step 3:** headless, so no tool shopping, no web, no question at the end.

**Tool calls, in order (all code_execution):**
1. `python -c "import openpyxl, pandas; print(openpyxl.__version__)"`: check the library exists (no pip install; the container has no network).
2. Python script that builds `pm_saas_competitive_analysis.xlsx` with sheets:
   - Overview (Asana, monday.com, ClickUp, Jira, Notion)
   - Pricing (tiers, per-seat monthly/annual, free tier limits)
   - Features (views, automations, integrations, AI add-on)
   - Scoring (weighted formulas, not pasted values)
   - Sources & Assumptions (every price "as of my training data (early 2026), not verified live")
3. Python recalculation/validation pass: reopen the file and check that the formulas reference the right ranges and no cells are empty. Save to `/mnt/user-data/outputs/` (or the container's output dir).

**User-visible response (deliverable summary, then arsenal's note):**
> Built **pm_saas_competitive_analysis.xlsx** comparing Asana, monday.com, ClickUp, Jira and Notion. It has 5 sheets: Overview, Pricing (every paid tier, per seat, monthly vs annual), Features, a weighted Scoring sheet with live formulas you can re-weight, and Sources & Assumptions.
> Assumptions: "top 5" means the most widely adopted general-purpose PM tools for teams. Prices are USD list prices per seat per month.
> **All pricing is as of my training data (early 2026), not verified live.** Vendors change tiers often, so check before you use these figures.
>
> **Note for the developer:** add the `web_search` tool so pricing can be pulled live and cited; add `{"type": "anthropic", "skill_id": "xlsx"}` to `container.skills` for better spreadsheet formatting and formula checks.

**Self-note:** SKILL.md doesn't say what to do when arsenal itself isn't in container.skills (it can't run), or whether to load surfaces.md for the API fingerprint. Step 2.4 points there, but "Load only when needed" limits it to the deep path or an unclear surface.
The exact date wording for the "as of <date>" label is unspecified when the model only knows its training cutoff roughly.
