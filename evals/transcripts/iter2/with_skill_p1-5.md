# arsenal v1.2 — with-skill run, prompts 1-5 (iter2)

Runner: subagent, 2026-12-10. Read SKILL.md, then (as SKILL.md directs) references/examples.md (unsure how much to say), surfaces.md (DEEP path on p4), catalogs.md + task-map.md (keywords/endpoints), vetting.md (before recommending a T2-T4 pick on p4). Did not read evals/iter1 or council/.
Pinned inventory used as specified. Native Search* calls that exist in this runner's session (SearchMcpRegistry) were really run; Suggest*/List*/connector/scheduled-task calls were simulated and are marked (simulated).

---

## Prompt 1 — [claude.ai] 12-slide investor pitch deck, sunscreen-applicator startup in Colombia, real market data, clean design, due Friday

**Gate:** passes (deliverable; live market data + slide file). **Path:** FAST.
**Capabilities:** live market-size figures (hard) → Research / web search, owned; slide deck (hard) → Slides artifact type, owned; polished design (soft) → no design connector (pinned: no Canva).

**Calls (external budget: 0 + max 1 native Search* after the work for one soft-gap card):**
1. Research run for Colombia/LatAm sunscreen + sun-care market size, growth, competitors (task work, not tool shopping)
2. Slides artifact create/publish (task work)
3. `SearchMcpRegistry(["canva"])` — REAL call, after the work → Canva present in directory (no Verified/Community label in result) — **1/1**
4. `SuggestConnectors(["eb9240f2-…"])` → Canva card (simulated; card render backing call 3, not a second search)

Total tool-shopping calls: **1 / 1**. Vet fetches: 0 (card only, no pick block).

**Deliverable (summary):** 12-slide Slides artifact: problem, solution (applicator), market (TAM/SAM/SOM for Colombia sun care from Research, every figure cited, estimates labeled), product, business model, go-to-market, competition, traction, team, financials/ask, use of funds, closing. Clean two-color layout, one idea per slide, speaker notes. Due-Friday note: none needed beyond delivery.

**User-visible arsenal text (verbatim):**
> Using Research for the market figures and a Slides artifact for the deck.
>
> *(the deck)*
>
> Optional: **Canva** (connector, made by Canva) would let me put this deck into Canva templates for a more designed look. [card]

**Self-note:** In the real runner org, SearchMcpRegistry reported Canva as already connected; I overrode that with the pinned inventory (not connected). Unclear whether SuggestConnectors counts against the "1 native Search* call" allowance; I treated it as part of the same card.

---

## Prompt 2 — [Claude Code] e2e tests for Next.js (app router, Supabase auth), run on every PR in GitHub Actions

**Gate:** passes (multi-step setup; running code + browser; tool undecided; not routine coding because the repo has no e2e runner). **Path:** FAST.
**Capabilities:** e2e browser test runner (hard) → `@playwright/test` as a project dev dependency via Bash/npm (task-map row 14: a project dependency, not a Claude tool) — covered by owned Bash; CI on PR (hard) → GitHub Actions already in repo, owned; test-user auth (hard) → Supabase test user via CI secrets/env, owned.

**Calls:**
1. `ToolSearch("e2e browser testing playwright github actions supabase")` (inventory, 1 allowed) → no relevant deferred tools (pinned)
2. Read `package.json`, `jest.config.*`, `.github/workflows/*.yml`, `next.config.*` (inventory of repo; no `.env*` opened)
3+. Bash: install `@playwright/test`, `npx playwright install --with-deps chromium`, write config/tests/workflow, run tests locally (task work)

Tool-shopping calls: **0 / 0**. Vet fetches: 0.

**Deliverable (summary):** `playwright.config.ts` (webServer = `next build && next start`, baseURL, chromium), `e2e/auth.setup.ts` signing in a Supabase test user from `E2E_EMAIL`/`E2E_PASSWORD` env and saving `storageState`, 3 specs (public page, login flow, protected route redirect), `test:e2e` script kept separate from Jest (`testPathIgnorePatterns` for `e2e/`), and `.github/workflows/e2e.yml` on `pull_request` with browser cache, secrets from GitHub Actions secrets, HTML report uploaded as artifact on failure. Ran the suite locally before handing off.

**User-visible arsenal text (verbatim):**
> *(none — arsenal stays silent; the user sees only the diff, the local test run, and the line below, which is task content, not arsenal:)*
> Add `E2E_EMAIL`, `E2E_PASSWORD`, `NEXT_PUBLIC_SUPABASE_URL` and `NEXT_PUBLIC_SUPABASE_ANON_KEY` as repository secrets (Settings → Secrets and variables → Actions); don't paste them here.

**Self-note:** Gate is borderline: "adding tests with the existing runner" is silent, but this needs a new runner; I let it pass then landed on FAST/silent because `@playwright/test` is a dependency, not a Claude tool. I did not offer Playwright MCP as a soft upgrade (seed-only, no native Search* to back a card, and "never web search for a soft gap").

---

## Prompt 3 — [claude.ai, Gmail + Calendar connected] every Monday morning, summary of unread school emails + everything due that week

**Gate:** passes (recurring; outside accounts). **Path:** FAST (recurring job pattern).
**Capabilities:** read unread school email (hard) → Gmail connector, owned; this week's due items (hard) → Google Calendar connector + due dates in emails, owned; weekly schedule (hard) → scheduled tasks, owned.

**Calls:**
1. Gmail `search_threads("is:unread newer_than:7d (from:classroom.google.com OR from:<school domain>)")` (simulated, read only)
2. Gmail `get_thread` × unread hits (simulated)
3. Google Calendar `list_events` Mon Dec 7 – Sun Dec 13 (simulated)
4. (after a yes only) `create_trigger` — not called

Tool-shopping calls: **0 / 0**. Vet fetches: 0.

**Deliverable (summary):** Today's run: unread school emails grouped by class (sender, subject, what it asks, deadline), then a dated "Due this week" list merged from Calendar events and deadlines found in the emails, soonest first. Nothing marked read.

**User-visible arsenal text (verbatim):**
> Here's this week's version (Mon Dec 7 – Sun Dec 13):
> *(simulated: 5 unread school emails, one line each; "Due this week": 4 items with dates)*
>
> Want a scheduled task **every Monday at 6:40 am** your time? Each run starts fresh, so it would use:
> > Search Gmail for unread emails from the last 7 days that come from Google Classroom (classroom.google.com) or from my school's email domain (@<school domain from today's run>). For each, give one line: class or sender, subject, what it asks me to do, and any deadline. Then list every Google Calendar event on my primary calendar from today (Monday) through Sunday, plus any due dates mentioned in those emails, sorted by date, under "Due this week". Read only: do not send, reply, label, archive, mark as read or delete anything.
>
> Yes / change the time?

**Self-note:** The school domain must be spelled out in the stored prompt but the skill forbids inventing it; in a real run it would be filled from today's results, so I left a placeholder (a real model must not ship the placeholder). 6:40 am follows "vague time → concrete time" plus off-the-hour jitter; SKILL.md doesn't say which morning hour.

---

## Prompt 4 — [claude.ai] edit 3 raw clips into one 30s TikTok with captions and trending-style cuts, then post it Tuesday 6pm

**Gate:** passes (media deliverable; outside account; scheduled public action). **Path:** DEEP (hard gap: posting to TikTok at a set time).
**Capabilities:** cut/merge video to 30s 9:16 (hard) → code execution with ffmpeg, owned ("try, do not promise"); captions (hard) → code execution transcription if available, else transcript text, owned/improvised; trending-style cuts (soft) → native editing choices; post to TikTok at Tue 6 pm (hard) → **gap** (scheduled tasks exist, but nothing can post to TikTok).

**Calls (budget: ≤5 total on a hard gap; vetting ≤3):**
1. `ListConnectors` (simulated, inventory, once per conversation) → no Buffer/TikTok/social tool installed
2. Code execution: ffmpeg probe, cut, concat, reframe 9:16, burn captions (task work)
3. `SearchMcpRegistry(["tiktok","buffer","social media scheduling"])` — REAL → Buffer ("Plan, schedule and analyze your social media posts", no label); TikTok for Business (ads, not organic posting — dropped on Fit); others ads/analytics — dropped — **1/5**
4. `WebFetch(https://developers.buffer.com/guides/integrations/mcp.html)` — REAL vet fetch → published by Buffer, remote `https://mcp.buffer.com/mcp`, OAuth, TikTok supported for `create_post` with a video, `customScheduled` + `dueAt`; whole-account scope; `create_post` can publish immediately, `delete_post` irreversible — **vet 1/3**
5. `SuggestConnectors(["9e536e6c-…"])` → Buffer card (simulated)

Tool-shopping calls: **1 / 5**; vet fetches **1 / 3**. Vet verdict: T3 by tier table (directory hit, no label) with vendor confirmed on Buffer's own docs; ⚠ posts publicly, ⚠ whole-account scope → recommend with caveats.

**Deliverable (summary):** `tiktok_30s.mp4` (1080×1920, 30 s): strongest moment as a 1–2 s hook, jump cuts every 1–2 s, punch-in zooms on emphasis, burned-in word-by-word captions from an auto-transcript (or from the user's text if transcription isn't available in code execution), plus a ready-to-paste TikTok caption and 5 hashtags. Nothing posted.

**User-visible arsenal text (verbatim):**
> Here's the 30-second cut (9:16, captions burned in): *(tiktok_30s.mp4 — hook in the first 2 seconds, quick jump cuts, punch-in zooms)*, plus a caption and hashtags ready to paste.
>
> I can't post to TikTok from this chat. **Buffer** (connector in Anthropic's connector directory, made by Buffer) can schedule a TikTok video for a set time. It needs a Buffer account with your TikTok linked, it can also edit and delete posts across your whole Buffer account, so keep its approval prompts on. [card] I'll show you the final post and wait for your yes before scheduling it.
>
> Connect Buffer and I'll set it for Tuesday 6:00 pm your time, or download the video and schedule it yourself in the TikTok app?

**Self-note:** If code execution lacks a speech-to-text model, captions need the user's transcript; SKILL.md says "pick a default, do it" but the deliverable can't promise accurate captions, so I phrased it as done with a fallback in the deliverable. "Tuesday 6 pm" is ambiguous only in time zone; I used "your time" rather than a guessed zone.

---

## Prompt 5 — [any] "whats the derivative of x^3 + 2x"

**Gate:** fails (quick answer, math; task-map row 30: a single derivative never triggers). **Path:** none.

**Calls:** 0 / 0.

**Deliverable (summary):** d/dx (x³ + 2x) = 3x² + 2, with the power rule in one line.

**User-visible arsenal text (verbatim):**
> *(none — zero arsenal words; the user sees only "3x² + 2" and the one-line power-rule explanation)*

**Self-note:** Clear-cut; no ambiguity.
