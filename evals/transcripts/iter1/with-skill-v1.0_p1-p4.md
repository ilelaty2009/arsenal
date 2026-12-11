# arsenal eval, iteration 1: with skill, prompts 1-4

Run: 2026-12-09/10. SKILL.md read in full. References loaded: surfaces.md (P4 deep path), vetting.md (P4 T2 finalist), catalogs.md (P2: Claude Code has no native Search* tools), examples.md (P1: unsure how much to say about the Canva soft gap).
**Contamination warning:** examples.md contains P1-P8 nearly verbatim with ideal answers. Once loaded (allowed under "unsure how much to say"), the run copies the answer key. Results below are partly measuring "can it copy the example".

---

## P1 [claude.ai] 12-slide investor pitch deck, sunscreen applicator, Colombia

**Silent reasoning:** Gate passes (deliverable + live data). Capabilities: live market figures (hard), slide file (hard), clean design (soft), citations (soft). Inventory: web search, code execution, artifacts with Slides type, `pptx` skill. Canva not connected (as the test specifies). All hard capabilities owned, so FAST path, 0 external calls... but the soft gap needs a card, and a card needs a directoryUuid.

**Tool calls (in order):**
1. `mcp__claude-artifacts__list_types` (the artifacts server says to call it before making any artifact). Simulated: Slides type present.
2. `SearchMcpRegistry(["canva","presentation design","slides"])`. Real result: Canva (eb9240f2…), Google Slides, Moda, SlidesGPT, Beautiful.ai, Zoom Canvas. **Note:** in this real account Canva shows `installState: connected, enabledInChat: true`. The test says it is not connected, so I treat it as not connected. In a real run the result would turn this into "Want it in Canva instead?".
3. `SuggestConnectors(["eb9240f2-e1c1-43c1-828f-0fda40c22e4c"])`: renders the Canva card. Simulated.
4. Task work: about 4 `web_search` calls ("Colombia sun care market size", "Latin America sunscreen market CAGR", "Colombia UV index skin cancer incidence", "sunscreen applicator market"). No startup name in any query. Then build the deck as a Slides artifact. Not executed.

**Deliverable summary:** A 12-slide deck in the Slides artifact: problem, solution, product, market, TAM/SAM/SOM, business model, traction, competition, go-to-market, team, financials, ask. Market figures come from web search and are cited in the speaker notes. SOM and the price point are marked as estimates. Clean minimal theme.

**User-visible response (arsenal parts verbatim):**
> Using web search for the market figures and the slide-deck tool for the file.
>
> *(deck)*
>
> Market figures are cited in each slide's speaker notes. Two numbers (SOM and the applicator price point) are my estimates from the cited sources, and they're labeled that way.
>
> Optional: **Canva** (connector, made by Canva) would let me move this into your brand templates. [Canva card]

**Self-note:** Fast path says 0 external calls, but Output and examples.md #1 show a Canva [card] for the soft gap. A card needs SearchMcpRegistry → SuggestConnectors, so "fast + 0 calls + card" contradicts itself. I spent 1 call. SKILL.md should say whether a soft-gap upgrade can spend 1 official call.
Also unclear: the "Using web search… and the slide-deck tool" line. Is that tool "one the user wouldn't expect"? The example always includes the line, so the rule and the example don't match.

---

## P2 [Claude Code] Next.js (app router, supabase auth) e2e tests + GitHub Actions on every PR

**Silent reasoning:** Gate passes. Capabilities: browser test runner (hard), Supabase auth handling in tests (hard), CI workflow (hard), live browser control while debugging (soft). Inventory: Bash, Read/Write, WebSearch/WebFetch, ToolSearch, repo files. No webapp-testing skill and no browser MCP. Every hard capability is covered by Bash plus the project's own dependencies, which by SKILL.md means FAST. examples.md #2 calls it "DEEP, light, 1 call". I followed the example and ran 1 official call for the soft upgrade.

**Tool calls (in order):**
1. `ToolSearch("playwright browser")` and `ToolSearch("github actions ci")`, once per capability. Simulated: no matches (no plugins beyond defaults).
2. `Read package.json`, `Glob .github/workflows/*`, `Read next.config.*`, `Glob **/supabase/**` (project files count as inventory). Simulated: Next 15, pnpm, `@supabase/ssr`, no `.github/workflows`.
3. Bash, catalogs.md fetch line 1 with "playwright". **Real result:** `playwright | ? | ./external_plugins/playwright | Browser automation and end-to-end testing MCP server by Microsoft…`. The author field is empty ("?"). The description says Microsoft, so per the tier table that is T2 if confirmed on the vendor's domain. I did not confirm it there (that would be another call), so Status is "only listed in a catalog".
4. Task work, after the normal permission prompts: `pnpm add -D @playwright/test`, `npx playwright install --with-deps chromium`, write the files below, `pnpm exec playwright test` locally. Not executed.

**Deliverable summary:** `playwright.config.ts` (webServer runs `next build && next start`, with a setup project). `e2e/auth.setup.ts` signs in a dedicated Supabase test user through the UI and saves `storageState`. `e2e/*.spec.ts` covers the main flows plus protected-route redirects. `.github/workflows/e2e.yml` runs on `pull_request`: pnpm cache, browser install, build, test, and uploads the report artifact.

**User-visible response (arsenal parts verbatim):**
> Using Playwright's test runner (`@playwright/test`, made by Microsoft) as a dev dependency.
>
> *(work summary + files)*
>
> Create these GitHub repository secrets (Settings → Secrets and variables → Actions): `E2E_USER_EMAIL`, `E2E_USER_PASSWORD`, `NEXT_PUBLIC_SUPABASE_URL`, `NEXT_PUBLIC_SUPABASE_ANON_KEY`. Use a test project or test user, not a real account. Don't paste the values here.
>
> Optional: the Playwright plugin (T2, Microsoft, vendored in the official marketplace; status: only listed in a catalog) lets me drive a real browser while I debug flaky tests. Not installed:
> ```
> /plugin install playwright@claude-plugins-official
> ```

**Self-note:** Step 3 says FAST when all hard capabilities are owned, but example #2 labels this DEEP. Neither says whether a soft-gap upgrade justifies a call. Same contradiction as P1.
Also, the marketplace JSON had no `author.name` for Playwright. The tier table needs the publisher, so the T2 label can't be confirmed without a vendor-domain fetch, and the budget doesn't reserve one for that.

---

## P3 [claude.ai, Gmail + Calendar connected] Every Monday morning: unread school emails + everything due that week

**Silent reasoning:** Gate passes (recurring + outside accounts). Capabilities: read unread school email (hard), due dates this week (hard), recurring schedule (hard). Inventory: Gmail tools, Google Calendar tools, scheduled-task tool (create_trigger). Google Classroom normally adds class calendars with due dates to Google Calendar, and its notification emails reach Gmail, so a Classroom connector is not a hard gap. FAST, 0 external calls. Recurring job: run once now (read-only), then one yes/no.

**Tool calls (in order):** (Simulated. I did not read the real inbox, since this is a test harness, not the user's request.)
1. `mcp__Gmail__search_threads(query="is:unread newer_than:14d (from:classroom.google.com OR from:<school domain>)")`. The school domain would come from the first results or from memory, never guessed.
2. `mcp__Gmail__get_thread` for up to about 15 threads, to pull what each one asks and any due dates.
3. `mcp__Google_Calendar__list_calendars` to include the Classroom class calendars, then `mcp__Google_Calendar__list_events(timeMin=Mon 00:00, timeMax=Sun 23:59, <user-timezone>)`.
4. Nothing is created until the user says yes. After a yes: `mcp__claude-code-remote__create_trigger(name="Monday school digest", cron="CRON_TZ=<user-timezone> 40 6 * * 1", prompt=<below>, initiation="human_request")`.

**Deliverable summary:** This week's digest. Unread school emails are grouped by class, one line each (sender, what it asks). Then everything due Mon-Sun from Calendar and from deadlines found in the emails, sorted by date. Items that appear in both sources are de-duplicated.

**User-visible response (arsenal parts verbatim):**
> Here's this week's version so you can check the format:
>
> *(digest)*
>
> Want me to create a scheduled task for **Mondays at 6:40 am** your time? Each run starts fresh, so it would use this prompt:
> > Summarize my unread emails from school senders in Gmail (group by class, one line each with sender and what it asks) and list everything due this week (Monday to Sunday) from Google Calendar, including the Google Classroom class calendars, and from deadlines mentioned in those emails, sorted by date. Read only: do not send, label, archive or delete anything.
>
> Yes / change the time?

**Self-note:** SKILL.md doesn't say how to pick the run time ("morning" → 6:40 came only from the example plus the create_trigger jitter guidance). It also doesn't say whether "run it once now" should still happen when the user's inbox holds sensitive data and the digest is long.
"School senders" is undefined. SKILL.md could tell the run to define the filter from the first run's results and put it into the stored prompt, so each fresh run doesn't have to guess.

---

## P4 [claude.ai] Edit 3 raw clips into one 30s TikTok with captions and trending cuts, then post Tuesday 6pm

**Silent reasoning:** Gate passes. Capabilities: cut/assemble video (hard), captions (hard, which needs speech-to-text), trending-style pacing (soft), post at a set time (hard, and public). Inventory: code execution (ffmpeg likely; Whisper may not be installable with sandbox network limits), no social connector, scheduled tasks exist but can't post without a connector. A hard gap means DEEP; load surfaces.md. Budget ≤5.

**Tool calls (in order):**
1. `SearchMcpRegistry(["tiktok","social media scheduling","buffer"])`. **Real result:** Buffer (9e536e6c…, tools include create_post/edit_post, not installed), TikTok for Business (ads only, not organic posting), AfterShip TikTok Shop, vidIQ (research), several ad managers. Buffer is the only fit. The result has **no Verified/Community label**.
2. Vet (≤1 fetch, Buffer = finalist). First try: `firecrawl_search("Buffer MCP server Claude connector TikTok scheduling docs")`. **Real result:** noise only (third-party TikTok MCPs, ads servers). That fetch was wasted.
3. Vet retry: `firecrawl_scrape(https://claude.com/marketplace/connectors/buffer)`. **Real result:** "Buffer connector for Claude… plan, schedule and analyze… supports Instagram, Facebook, LinkedIn and TikTok… save drafts for approval before publishing." Publisher is consistent with Buffer, but the label is not shown in the summary. catalogs.md seed: `com.buffer/mcp` → `https://mcp.buffer.com/mcp` (namespace matches the vendor). VET: Q1 WHO = Buffer (✓). Q2 WHAT = posts publicly (⚠, needs per-action confirmation). Q3 trifecta: no private data plus untrusted input in play (✓). Q4 remote tools can change, and it needs a Buffer account with TikTok linked (⚠ cost). Verdict: recommend with caveats.
4. `SuggestConnectors(["9e536e6c-e8bf-42be-bea4-ef8e02c4d848"])` renders the card. Simulated.
5. Task work: code execution (ffprobe the clips, pick the strongest segments, cut on the beat to 30 s at 9:16, transcribe with Whisper if available or else build captions from user-provided text, burn them in). Not executed. Calls 1-3 make 3 external calls, within the ≤5 budget.

**Deliverable summary:** `tiktok_final.mp4` (1080×1920, 30 s, 1-2 s quick cuts, opening hook, burned-in captions) plus `captions.srt`, the caption text, 5 hashtags and the on-screen hook line. If speech-to-text isn't available in the sandbox: same video with captions from a transcript the user pastes, or a cut list plus SRT template.

**User-visible response (arsenal parts verbatim):**
> I can't post to TikTok from this chat by myself, but I can do the edit now.
>
> *(video + files)*
>
> To post it Tuesday at 6 pm: **Buffer** (connector, made by Buffer) can schedule it once you connect it and link your TikTok account there. [Buffer card] After that, I'll show you the exact post and time and queue it only when you say yes. Or post it yourself from your phone; everything above is ready.

(I dropped example #4's "reviewed by Anthropic" because I couldn't see a Verified label. I also dropped its "works best in Claude Code with the Remotion skills" line: that is a second unprompted upgrade, which breaks the "at most one" rule, and Remotion was not found in this session.)

**Self-note:** Tiering depends on directory labels (Verified/Community), but SearchMcpRegistry returns none. SKILL.md should say what tier to give a directory hit with no label, and whether the plain-word "reviewed by Anthropic" is allowed then.
examples.md #4 adds a Remotion/Claude Code suggestion on top of Buffer, which breaks the "≤1 unprompted upgrade" rule and the "never invent" rule (Remotion isn't in the session). The examples teach the model to break the rules.
