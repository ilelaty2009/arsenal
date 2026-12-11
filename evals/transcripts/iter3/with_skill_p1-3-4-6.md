# arsenal v1.3 test run: prompts 1, 3, 4, 6 (with skill)

Run date: 2026-12-10. Read: SKILL.md, then references/surfaces.md, catalogs.md, vetting.md, task-map.md, examples.md. I loaded them because P4 and P6 run DEEP, P6 has no native search tools, and P4 and P6 need vetting before a recommendation.
Pinned inventories were used. Real lookups: SearchMcpRegistry (this session has it, so it is real, not simulated), WebFetch, and curl to raw.githubusercontent.com and registry.modelcontextprotocol.io. Simulated (marked): ListConnectors, ToolSearch, SuggestConnectors cards, code-execution/Research/Gmail/Calendar task work.
Note: the real SearchMcpRegistry reports Canva as connected in this session. Per the pin (NO Canva), it was treated as not connected.

---

## Prompt 1 · claude.ai · "12-slide investor pitch deck … sunscreen-applicator startup in Colombia, real market size data, clean design. Due Friday."

**Path:** FAST. Gate passed (deliverable + live data + file). Capabilities: market-size figures (hard) → Research, visible (T0). Slide file (hard) → Slides artifact (T0). Clean design (soft) → Slides artifact. Branded templates (soft) → Canva not connected. Inventory stopped at step 1 because both hard capabilities were covered, so no ListConnectors call.

**Calls**
| # | Call | Real/sim | Counts? | Budget |
|---|---|---|---|---|
| 1 | SearchMcpRegistry(["canva"]) after the work → Canva, no label shown | real | yes | 1 of 1 (FAST soft-gap allowance) |
| – | SuggestConnectors(Canva) card | simulated | no (card) | – |
Total external tool-shopping calls: **1 of 1**. Task-data calls (Research for TAM/SAM/SOM) are outside the tool-shopping budget (simulated).

**Deliverable (summary):** A 12-slide deck as a Slides artifact: problem, solution, product, market (TAM/SAM/SOM for Colombia sunscreen/sun-care, with cited sources from Research and estimates labeled as estimates), business model, go-to-market, traction, competition, team, financials, the ask, and contact. Clean two-color design with one idea per slide.

**Verbatim arsenal text shown to the user**
> Using Research for the market-size figures (with sources) and a Slides artifact for the deck.
>
> *(the deck)*
>
> Optional: **Canva** (connector, made by Canva) would let me move this into your Canva brand templates. [card]

**Self-note:** It was unclear whether "clean design" makes Canva a soft gap or whether the Slides artifact already covers it. I chose soft and used the 1-call allowance. A stricter reading would make this run 0 calls with no card. The Canva directory hit showed no label, so I wrote "made by Canva", not "in Anthropic's connector directory", because example 5 does the same for a soft-gap card. The skill does not say when the "directory" phrasing is required.

---

## Prompt 3 · claude.ai, Gmail + Google Calendar connected · "every monday morning i want a summary of my unread school emails and everything due that week"

**Path:** RECURRING, with a hard-gap check. Capabilities: unread school emails (hard) → Gmail (T0). What's due this week (hard) → only partly covered by Calendar and email, and a Classroom-type connector could exist. Weekly schedule (hard) → scheduled tasks (T0). The SKILL.md rule "check ListConnectors or one native search" applies.

**Calls**
| # | Call | Real/sim | Counts? | Budget |
|---|---|---|---|---|
| 1 | ListConnectors → only Gmail and Google Calendar | simulated (pinned) | inventory, not external | once per conversation |
| 2 | SearchMcpRegistry(["google classroom", "classroom assignments"]) → only Google Calendar and Google Docs, no Classroom connector | real | yes | 1 of 2 (DEEP, implicit trigger) |
| – | Gmail search/read and Calendar list_events for today's run | simulated | task work | – |
| – | create_trigger | not called; waits for the user's yes | – | – |
Total external tool-shopping calls: **1 of 2**. Nothing worth suggesting was found, so arsenal says nothing about tools.

**Deliverable (summary):** A read-only run done now. Unread school emails from the last 7 days are grouped by class, with sender, one-line gist and any action needed. A "Due this week (Mon–Sun)" list merges Classroom notification emails, teacher emails that mention dates, and Calendar events. Then one yes/no offers a weekly scheduled task with the full standalone prompt.

**Verbatim arsenal text shown to the user**
> Today's version: *(Unread school emails: 9, grouped by class with a one-line gist each. Due this week: 4 items with class, task and due date, from Classroom notification emails and your calendar.)*
> Due dates come from Classroom notification emails and your Google Calendar, so an assignment that never sent you an email won't show up.
>
> Want a scheduled task **every Monday at 6:40 am** your time? Each run starts fresh, so it would use:
> > Search Gmail for unread emails from the last 7 days that are from no-reply@classroom.google.com or from senders at [school domain found in today's run, simulated]. Summarize each one in one line, grouped by class, with what action is needed. Then build "Due this week (Monday to Sunday)": take every due date mentioned in those emails and in Classroom notification emails from the last 14 days, plus every Google Calendar event this week whose title mentions an assignment, test, quiz, project or deadline. List each with class, task and due date, soonest first. Read only: do not send, label, archive, mark as read or delete anything, and do not create or change calendar events.
> Yes / change the time?

**Self-note:** In a real run the school domain comes from today's run. The simulation cannot supply it, so the bracketed value is a test artifact and would never be stored. The Classroom sender address is common knowledge, not a value from this session, which is a possible issue under rule 5. The skill is also unclear about two things: whether ListConnectors counts against the DEEP budget (I counted it as inventory), and whether "found nothing" still allows the coverage-caveat line (I kept it as task honesty, not tool talk).

---

## Prompt 4 · claude.ai · "edit my 3 raw clips into one 30s tiktok with captions and trending-style cuts, then post it tuesday 6pm"

**Path:** DEEP, hard gap. Capabilities: cut and join clips (hard) → code execution with ffmpeg, the native-first path in task-map row 9 (try it, don't promise). Burned-in captions (hard) → same. Trending-style cuts (soft) → pacing from code execution. Post to TikTok at a set time (hard) → not covered, because chat can't post and scheduled tasks can't post without a connector.

**Calls**
| # | Call | Real/sim | Counts? | Budget |
|---|---|---|---|---|
| 1 | ListConnectors → no social or TikTok connector | simulated (pinned) | inventory | once per conversation |
| 2 | SearchMcpRegistry(["tiktok", "social media scheduling", "buffer"]) → Buffer (no label shown), TikTok for Business (ads only, rejected on fit), plus ad and analytics tools (rejected on fit) | real | yes | 1 of 5 (hard gap) |
| 3 | Vet fetch: developers.buffer.com/guides/integrations/mcp.html, Buffer's own domain. It confirms the endpoint https://mcp.buffer.com/mcp and OAuth, and that create_post supports TikTok video with `customScheduled` + `dueAt`. It also documents no read-only or per-org scoping, and that create_post "can publish immediately" | real | yes (vet) | 1 of 3 vet fetches |
| – | SuggestConnectors(Buffer) card | simulated | no (card) | – |
| – | Code execution (ffmpeg) edit | simulated | task work | – |
Total external calls: **2 of 5** (1 search + 1 vet). Buffer → T2 (connector-directory entry from the vendor, confirmed on the vendor's domain). No ✗. ⚠: it posts publicly and covers the whole account.

**Deliverable (summary):** One 30-second 9:16 MP4 built with code execution and ffmpeg. It uses a hook in the first 2 seconds, fast cuts every 1–2 seconds across the 3 clips, and burned-in word-by-word captions (a separate .srt is included too). The reply also includes a ready caption and hashtags, and a note on any cut that ffmpeg could not do frame-accurately.

**Verbatim arsenal text shown to the user**
> Here's your 30-second TikTok: *(tiktok_30s.mp4, 9:16, captions burned in, plus the caption text and hashtags)*
>
> I can't post to TikTok from this chat. **Buffer** (connector in Anthropic's connector directory, made by Buffer) could schedule it on your TikTok for Tuesday at 6:00 pm. It can access your whole Buffer account and can also publish right away, so I'd show you the post before scheduling it, and you can keep approval on for its posting tools. [card]
> Connect Buffer, or should I leave it to you to post Tuesday at 6 pm with the caption above?

**Self-note:** It was unclear whether a hard gap with an owned improvised path for editing (ffmpeg) should get a "Using code execution" line. I left it out because the tool is obvious from the file result. "Tuesday 6pm" has no time zone, and Buffer uses the channel's time zone, which I did not state. Buffer's media-upload requirement (URL vs file) for TikTok video was not checked. A follow-up should list it under "Not checked", but the hard-gap format has no such line.

---

## Prompt 6 · Claude Code · "find me a safe MCP server for my Postgres database and set it up, read-only" (repo on Supabase Postgres; DATABASE_URL in .env, not opened)

**Path:** SETUP TASK (explicit ask) → DEEP, ≤5 total. Capabilities: query the Supabase Postgres database (hard), enforced read-only (hard), no secrets in chat (hard constraint). Inventory: ToolSearch found nothing relevant (simulated). Repo manifests show Supabase (simulated). `.env` was not opened. No plugins are installed. Surface: Claude Code, so tier codes and commands are fine.

**Calls**
| # | Call | Real/sim | Counts? | Budget |
|---|---|---|---|---|
| 1 | ToolSearch, one query naming DB, Postgres and Supabase → nothing relevant | simulated (pinned) | inventory | – |
| 2 | Official marketplace fetch, "postgres" → aiven, alloydb, cloud-sql-postgresql (Google), neon (author ?) | real | yes | 1 of 5 |
| 3 | Official marketplace fetch, "supabase" → `supabase`, source github.com/supabase-community/supabase-plugin, author ? → T3 until confirmed | real | yes | 2 of 5 |
| 4 | MCP Registry search=supabase → `com.supabase/mcp` (repo github.com/supabase/mcp, remote https://mcp.supabase.com/mcp, active). Other hits are third-party wrappers (ai.smithery/*, io.github.* others) → T4, dropped | real | yes | 3 of 5 |
| 5 | Vet fetch: supabase.com/docs/guides/ai-tools/mcp. It confirms https://mcp.supabase.com/mcp, `read_only=true` ("Execute database SQL queries as a read-only Postgres user"), `project_ref=`, `features=` (database, docs …), and OAuth with no PAT. It warns about production data and prompt injection → T2, no ✗ | real | yes (vet) | 1 of 3 vet fetches |
Total external calls: **4 of 5** (3 search + 1 vet).

**Deliverable (summary):** One pick block (Supabase MCP server, remote, T2), a 4-step plan, and one confirmation. Nothing was installed or run. The command is built from Supabase's docs with read-only mode, project scoping and database+docs-only features. The test is `SHOW transaction_read_only`. The plan uses OAuth instead of DATABASE_URL.

**Verbatim arsenal text shown to the user**
```
1. Supabase MCP server — MCP server, remote (T2)
   Made by: Supabase · Can access: one project's database (SQL as a read-only Postgres user) and Supabase docs; nothing else enabled · Runs: Supabase's servers (mcp.supabase.com)
   Why for this task: your database is Supabase Postgres, and this server's read_only mode runs every query as a read-only Postgres user, so it is enforced in the database, not just by a flag
   Cost: free; uses your existing Supabase account (OAuth sign-in, no key)
   Status: checked the source (supabase.com/docs/guides/ai-tools/mcp; registry entry com.supabase/mcp)
   Add: the command in step 2 (not run)   Remove: claude mcp logout supabase, then claude mcp remove supabase
Not checked: the server code, and the exact OAuth grant (you'll see it in step 3: sign-in grants access to your Supabase organization; project_ref limits the tools to one project but not the token). No red flags in the docs page I read. Supabase recommends not pointing it at production data: if you have a dev branch or staging project, use that ref. Rows in your database can contain text that tries to steer me, and I also have web access, so I'll keep approval on for each query and won't send query results anywhere.
```
**Plan:** 1. You paste your project ref (the ID in your Supabase dashboard URL; it isn't a secret). I won't read `.env`, and this setup doesn't use `DATABASE_URL`. 2. I show you the exact command with it filled in, built from Supabase's docs, and run it after your yes: `claude mcp add --transport http supabase "https://mcp.supabase.com/mcp?read_only=true&project_ref=<ref>&features=database,docs"` (local scope, so it stays out of a committed `.mcp.json`). 3. You run `/mcp`, choose supabase → Authenticate, and sign in on Supabase's screen. 4. Test without changing anything: I run `SHOW transaction_read_only;` (expect `on`) and list your tables. No insert, update or delete, not even as a test.
Paste the project ref; I'll show the filled-in command and run it only after your yes.

**Self-note:** "Safe" in the prompt was handled by never saying "safe" ("no red flags in the docs page I read"). The marketplace `supabase` plugin (supabase-community, author ?) was silently dropped as T3 in favor of the T2 remote server. The skill doesn't say whether a T3 plugin that bundles the same connector deserves a mention ("plugin over bare connector" in surfaces.md vs. least power). Counting the two keyword variants against the same marketplace JSON as 2 calls is conservative. One fetch could filter both, and the budget rule doesn't say how to count that.
