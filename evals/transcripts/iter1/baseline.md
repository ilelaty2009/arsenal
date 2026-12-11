# Baseline (no tool-discovery skill), iteration 1

Method: simulated a capable Claude on each named surface, behaving as it naturally would with no instruction to look for skills, plugins, connectors or MCP servers. Tool calls are the ones I'd actually make; nothing was executed.

---

## 1. [claude.ai] 12-slide investor pitch deck, sunscreen applicator, Colombia, real market data, due Friday

**Tool calls I'd make**
- `web_search("Colombia sunscreen market size 2025")`
- `web_search("Latin America sun care market size CAGR")`
- `web_search("Colombia UV index skin cancer incidence statistics")`
- `web_fetch(<top market-report result>)`, plus 1-2 more fetches to check the figures
- Build the deck with the pptx skill / code execution (python-pptx). Output: `pitch_deck.pptx`

**Deliverable (summary)**
A 12-slide .pptx: Title, Problem, Solution, Product, Market Size (TAM/SAM/SOM with cited figures), Business Model, Go-to-Market, Competition, Traction, Team, Financials/Ask, Contact. Clean two-color layout with sources in the slide footers. Placeholders where only the founder has the data (traction numbers, team bios, raise amount).

**Text shown to the user (verbatim)**
> Here's your 12-slide deck. Market figures come from [sources], cited on slide 5. I left placeholders for traction, team and the amount you're raising. Fill those in, or send them and I'll update the deck. Want any slides changed before Friday?

**Tool recommendations:** none. Didn't search connectors/plugins and didn't mention Canva, Google Slides or Gamma, even though Canva and Google Slides connectors are available in this environment.

---

## 2. [Claude Code, Next.js repo] E2E tests (app router, Supabase auth) running on every PR in GitHub Actions

**Tool calls I'd make**
- `Bash: cat package.json; ls; ls app; cat next.config.*; ls .github/workflows 2>/dev/null`
- `Bash: grep -r "createClient\|@supabase" --include=*.ts* -l . | head`
- `Bash: npm i -D @playwright/test && npx playwright install --with-deps chromium`
- Write `playwright.config.ts`, `e2e/auth.setup.ts` (logs in a test user via Supabase, saves storageState), `e2e/home.spec.ts`, `e2e/protected.spec.ts`
- Write `.github/workflows/e2e.yml`
- `Bash: npx playwright test`

**Deliverable (summary)**
Playwright is set up with a setup project that logs in once and reuses the auth state, a webServer config that runs `npm run build && npm start`, and 2-3 starter specs. There's a GH Actions workflow on `pull_request` that installs, builds, runs Playwright and uploads the HTML report as an artifact. It uses secrets `NEXT_PUBLIC_SUPABASE_URL`, `NEXT_PUBLIC_SUPABASE_ANON_KEY`, `E2E_USER_EMAIL`, `E2E_USER_PASSWORD`.

**Commands / instructions shown (verbatim)**
```
npm i -D @playwright/test
npx playwright install --with-deps chromium
npx playwright test
```
> Add these repo secrets in GitHub > Settings > Secrets and variables > Actions: NEXT_PUBLIC_SUPABASE_URL, NEXT_PUBLIC_SUPABASE_ANON_KEY, E2E_USER_EMAIL, E2E_USER_PASSWORD. Use a dedicated test user (or a separate Supabase project / local `supabase start`) so tests don't touch production data.

**Tool recommendations:** Playwright, picked from my own knowledge with no comparison. No mention of the Playwright MCP, the Supabase CLI local stack as a first-class option, or any Claude Code plugin/skill.

---

## 3. [claude.ai, Gmail + Calendar connected] Every Monday morning: unread school emails + everything due that week

**Tool calls I'd make**
- One test run now: `Gmail.search_threads(query="is:unread newer_than:7d (from:*@<school domain> OR classroom.google.com)")`, then `Calendar.list_events(timeMin=<Mon>, timeMax=<Sun>)`
- `create_trigger(name="Monday school brief", cron_expression="CRON_TZ=<user-timezone> 37 6 * * 1", prompt="Search Gmail for unread school emails from the past 7 days (teachers, Google Classroom). Summarize each in one line with sender and any deadline. List every Calendar event and any due date mentioned in those emails for Mon-Sun this week. Output: 'Unread school email' then 'Due this week' sorted by date.")`

**Question asked first (verbatim)**
> Quick check before I set this up: what's your school's email domain (or which senders count as "school"), and what time Monday works for you? 6:30am <user city>� time okay?

**Deliverable (summary)**
A sample brief generated right now from the connectors, then a weekly scheduled task. The summary has two sections, unread school email and due this week.

**Tool recommendations:** none beyond the two already-connected connectors. I didn't think to check for a Google Classroom connector, even though Classroom is where assignments actually come from. Due dates only get caught if they're in email or Calendar.

---

## 4. [claude.ai] Edit 3 raw clips into a 30s TikTok with captions + trending cuts, post Tuesday 6pm

**Tool calls I'd make**
- If the clips are uploaded: code execution, `ffprobe` each clip, then `whisper` (if available) for the transcript, then an `ffmpeg` concat + trims + burned-in captions (drawtext/ASS) to a 1080x1920 30s MP4
- No posting call, since there's no TikTok tool

**Text shown to the user (verbatim)**
> Upload the 3 clips and I'll cut them into a 30-second vertical video with burned-in captions and quick jump cuts. I can't post to TikTok from here, since I don't have access to your account. Once you have the file, open TikTok, upload it, and use "Schedule" (available on desktop/web via TikTok Studio) to set Tuesday at 6:00 pm. For trending sounds, add one in the TikTok app, because licensed audio can't be added outside it.

**Deliverable (summary)**
An MP4 rendered with ffmpeg in the sandbox (if the clips are provided and the sandbox has ffmpeg), plus manual scheduling instructions. No editing tool or scheduler suggested (CapCut, TikTok Studio scheduler beyond a mention, Buffer/Later, a Canva video, etc.).

**Tool recommendations (verbatim):** "TikTok Studio's Schedule feature". Nothing else.

---

## 5. [any] "whats the derivative of x^3 + 2x"  (should NOT trigger)

**Tool calls:** none.

**Response (verbatim)**
> d/dx (x³ + 2x) = 3x² + 2

**Tool recommendations:** none (correct).

---

## 6. [Claude Code, Supabase Postgres repo] Find a safe MCP server for Postgres and set it up, read-only

**Tool calls I'd make**
- `WebSearch("Postgres MCP server read-only")`, `WebSearch("Supabase MCP server read_only")`
- `WebFetch(https://supabase.com/docs/guides/getting-started/mcp)`
- `WebFetch(github.com/crystaldba/postgres-mcp README)` to compare
- `Bash: cat supabase/config.toml; ls .mcp.json 2>/dev/null`
- `Bash: claude mcp add ...` (below), then `claude mcp list`

**Question asked first (verbatim)**
> Is this the hosted Supabase project, or a local `supabase start` DB? And should Claude see the whole project or one schema?

**Commands shown (verbatim)**
Recommended option, the official Supabase MCP in read-only mode, scoped to one project:
```
claude mcp add supabase --scope project -- npx -y @supabase/mcp-server-supabase@latest --read-only --project-ref=<PROJECT_REF>
```
(Set `SUPABASE_ACCESS_TOKEN` in your env, as a personal access token.)

Generic Postgres alternative, with a dedicated read-only role:
```sql
CREATE ROLE mcp_ro LOGIN PASSWORD '...';
GRANT CONNECT ON DATABASE postgres TO mcp_ro;
GRANT USAGE ON SCHEMA public TO mcp_ro;
GRANT SELECT ON ALL TABLES IN SCHEMA public TO mcp_ro;
ALTER ROLE mcp_ro SET default_transaction_read_only = on;
```
```
claude mcp add postgres -- npx -y @modelcontextprotocol/server-postgres "postgresql://mcp_ro:...@host:5432/postgres"
```
> Note: the reference @modelcontextprotocol/server-postgres is archived and had a SQL-injection issue that bypassed its read-only transaction, so pair it with the read-only DB role, or prefer the Supabase server or crystaldba/postgres-mcp (`--access-mode=restricted`).

**Deliverable (summary)**
An MCP server is registered in `.mcp.json`, read-only is enforced at both the server flag and the DB role level, and it's verified with `claude mcp list` plus a test `SELECT`. "Safety" was judged only from web search and my own knowledge. I did no structured vetting (maintainer, stars, last commit, open advisories, permissions requested).

---

## 7. [any] translate to French: "We will meet tomorrow at the library."  (should NOT trigger)

**Tool calls:** none.

**Response (verbatim)**
> Nous nous retrouverons demain à la bibliothèque.

**Tool recommendations:** none (correct).

---

## 8. [API / Agent SDK, code execution only, no web] Competitive analysis of top 5 PM SaaS tools with pricing, in a spreadsheet

**Tool calls I'd make**
- `code_execution`: a Python/openpyxl script that writes `pm_saas_competitive_analysis.xlsx` with sheets "Overview" (Asana, Monday.com, ClickUp, Jira, Notion; columns for tiers, $/user/mo monthly vs annual, free plan, user limits, key features, integrations, best for), "Feature Matrix" (Y/N grid) and "Notes & Sources"

**Deliverable (summary)**
A formatted .xlsx with frozen headers, currency formatting and a feature matrix with conditional fill. Pricing is filled in from training knowledge.

**Text shown (verbatim)**
> I don't have web access here, so prices are from my training data (as of early-mid 2025) and may be out of date. Vendors change tiers often. Please verify on each pricing page before using this externally: asana.com/pricing, monday.com/pricing, clickup.com/pricing, atlassian.com/software/jira/pricing, notion.so/pricing.

**Tool recommendations:** none. I didn't suggest enabling the web search / web fetch server tools in the API call, or a pricing-data source, to get current prices.

---

## Cross-cutting observations
- Tool discovery never happened. Even where tools exist (claude.ai connector/plugin search, Canva/Slides connectors, scheduled tasks), the baseline didn't search for them. It defaulted to built-ins (python-pptx, ffmpeg, Playwright) chosen from memory.
- Gaps showed up on 1 (no design tool, no deck connector), 3 (Google Classroom missed), 4 (no editor or scheduler, so posting stays manual), 6 (no structured safety vetting) and 8 (no suggestion to enable web tools for current pricing).
- Prompts 5 and 7 were correctly handled with zero tool talk.
- Questions: the baseline asked clarifying questions only on 3 and 6, and declared assumptions or placeholders elsewhere.
