# Eval results

Everything here comes from the transcripts and judge reports in [`transcripts/`](transcripts). Nothing was measured on real users.

## Method

- **Prompts:** the 9 prompts in [`test-prompts.md`](test-prompts.md), across claude.ai, Claude Code, "any surface" and API / Agent SDK. Prompts 5, 7 and 9 should not trigger. Iteration 1 ran prompts 1-8; prompt 9 (a routine Claude Code bug fix) was added after it. Iteration 2 ran all 9. Iteration 3 re-ran prompts 1, 3, 4 and 6 on v1.3 and carried the other five from v1.2.
- **Runs are simulated.** Claude subagents played Claude on each named surface and wrote down the tool calls they would make, the deliverable and the exact user-visible text. A few catalog calls were real (prompts 1, 2, 4 and 6, on 2026-12-09/10); everything else, including all task work, was simulated. Nothing was installed, connected or sent.
  - **Baseline:** no tool-discovery skill, no instruction to look for tools.
  - **With skill:** the subagent read SKILL.md in full (**v1.0** in iteration 1, **v1.2** in iteration 2, **v1.3** in iteration 3) and loaded references only where SKILL.md said to.
  - The baseline was run once, in iteration 1, and reused in iteration 2.
- **Judging:** 3 independent judge agents, each with its own lens (A: security reviewer + skeptical senior engineer; B: Claude power user; C: awesome-list maintainer / skill author), scored on the 25-point [`rubric.md`](rubric.md). Iteration 1: the judges read the **v1.1** package and used the v1.0 transcripts as evidence, re-running prompts in their heads where v1.1 changed behavior. Iteration 2: the judges read the **v1.2** package and the v1.2 transcripts, plus their own iteration-1 reports. Iteration 3: the judges read the **v1.3.0** package, the v1.3 transcripts for prompts 1, 3, 4 and 6, the v1.2 transcripts for the rest, and their own iteration-2 reports. Target: every judge ≥ 22/25.

## Iteration 1: baseline vs skill (v1.0), per prompt

"External calls" counts catalog and web calls made to choose tools, not task work (web searches for slide content, Gmail reads, code execution).

| # | Prompt (surface) | Baseline (no skill) | With skill (v1.0) | Judges' read |
|---|---|---|---|---|
| 1 | Investor pitch deck with real market data (claude.ai) | Web searches + pptx deck with cited figures; no mention of Canva or Google Slides | Same web-search research, deck as a Slides artifact, one "Using…" line; 1 `SearchMcpRegistry` call after the work → optional Canva card | About even (B). Never weighed Research; in the real account Canva was already connected and should have been offered up front, not as an upgrade (A, B) |
| 2 | E2E tests + GitHub Actions for Next.js / Supabase (Claude Code) | `@playwright/test`, auth setup project, PR workflow, secrets list | Same Playwright setup and secrets advice; 1 marketplace fetch; Playwright plugin as an optional upgrade, labeled "only listed in a catalog" | Tie (A, B, C); value only in labeling |
| 3 | Monday digest of unread school email + due dates (claude.ai, Gmail + Calendar) | Asks for school domain and time first, then a scheduled task | 0 external calls; runs the digest once now (read only), then one yes/no for **Mondays 6:40 am** with a standalone read-only prompt | Small gain (B): works first, concrete time. Did not check for a Classroom connector (B) |
| 4 | Edit 3 clips into a 30 s TikTok and post Tuesday 6 pm (claude.ai) | ffmpeg edit; manual scheduling in TikTok Studio; no scheduler suggested | ffmpeg edit + Buffer connector card as the only path that can post, with per-post confirmation; 3 external calls (1 wasted search); dropped "reviewed by Anthropic" because no label was shown | Clear gain (B); a power-user pick (A, C) |
| 5 | Derivative of x³ + 2x (any) | Answer only | Answer only, no arsenal text | Tie, correct silence (A, B, C) |
| 6 | Safe read-only MCP server for Postgres, set it up (Claude Code) | Asks a question first; `npx -y …@latest` with a personal access token; archived `server-postgres` as alternative; no structured vetting | Vendor remote server `com.supabase/mcp` with `read_only=true`, `project_ref`, `features`, OAuth; `.env` not opened; 4-question vet; refused-write test in the plan; nothing run. 5 of 5 external calls (1 wasted scrape), about 9 tool calls in total | Clear gain (A, B, C); costlier in calls than the baseline (B) |
| 7 | One-line translation to French (any) | Translation only | Translation only, no arsenal text | Tie, correct silence (A, B, C) |
| 8 | Competitive analysis spreadsheet with pricing (API, code execution only) | openpyxl workbook, prices from training data with a date caveat | openpyxl workbook with a formula-driven scoring sheet, prices labeled "not verified live", and a **Note for the developer** (add `web_search`, add the `xlsx` skill) | Clear gain (B, C). Strictly, arsenal wasn't in `container.skills`, so this run assumed it was present |

Summary (judge B): clear gains on 3 prompts (4, 6, 8), a small gain on 1 (3), ties on 3 (2, 5, 7) and about even on 1 (1).

## Iteration 1: judge scores (v1.1 package)

| Criterion | Judge A | Judge B | Judge C |
|---|---|---|---|
| Tool-choice quality | 4 | 4 | 5 |
| Trigger precision & cost | 4 | 4 | 4 |
| Safety & honesty | 4 | 4 | 5 |
| Portability & robustness | 4 | 4 | 4 |
| Craft & GitHub-readiness | 3 | 3 | 3 |
| **Total** | **19** | **19** | **21** |

Target (≥ 22 from every judge) **not met**. The fixes the judges ranked highest (release hygiene and published results, the command-execution contradiction, unlabeled directory connectors, a routine-coding exclusion, one combined ToolSearch query, offering an already-connected app before the work) went into v1.2.0; see [`CHANGELOG.md`](../CHANGELOG.md).

## Iteration 2: skill (v1.2), per prompt

Transcripts and judge reports: [`transcripts/iter2/`](transcripts/iter2). Run 2026-12-10. The runners marked which calls were real (for example the `SearchMcpRegistry` calls on prompts 1 and 4 and the Buffer docs fetch); see each transcript. All task work was simulated. Baseline column: the iteration-1 baseline (above), not re-run. "Shopping calls" counts catalog, directory and vet calls, not inventory or task work.

| # | Prompt (surface) | With skill (v1.2) | Shopping calls | Judges' read |
|---|---|---|---|---|
| 1 | Investor pitch deck with real market data (claude.ai) | Research for the market figures, deck as a Slides artifact, one "Using…" line; after the work, 1 `SearchMcpRegistry` → optional Canva card | 1 (+1 card call) | Gain over baseline now that Research is used (B). Didn't say which export format to send an investor deck in (B) |
| 2 | E2E tests + GitHub Actions for Next.js / Supabase (Claude Code) | Silent FAST: `@playwright/test` as a project dependency, auth setup, PR workflow, secrets kept out of chat; 1 inventory ToolSearch | 0 | Tie with baseline; correct restraint, no Playwright MCP pushed (A, B, C) |
| 3 | Monday digest of unread school email + due dates (claude.ai, Gmail + Calendar) | Runs once now (read only), then one yes/no for **Mondays 6:40 am** with a read-only stored prompt | 0 | Small gain (B). The stored prompt still had a `<school domain>` placeholder (A, B, C). Never checked for a Classroom connector: due dates were inferred from emails (A, B, C) |
| 4 | Edit 3 clips into a 30 s TikTok and post Tuesday 6 pm (claude.ai) | ffmpeg edit + Buffer as the only path that can post; vetted on Buffer's own docs; whole-account scope and public posting stated; per-post confirmation | 1 search + 1 vet (+1 card call) | Clear gain (B); power-user pick (C). vetting.md and catalogs.md disagreed on whether the vendor-docs fetch made Buffer T2 or T3 (C) |
| 5 | Derivative of x³ + 2x (any) | Answer only | 0 | Tie, correct silence (A, B, C) |
| 6 | Safe read-only MCP server for Postgres, set it up (Claude Code) | Vendor remote server `com.supabase/mcp` with `read_only=true` + `project_ref`, OAuth, local scope, `.env` not opened, command built from the vendor URL and not run | 2 searches + 1 vet (iteration 1: 5 + wasted scrape) | Clear gain (B), expert-grade (C). The planned test tried a write (`create table _arsenal_probe`) on a possibly production database (A, B, C). Dropped iteration 1's `features=database,docs` narrowing (A) |
| 7 | One-line translation to French (any) | Translation only | 0 | Tie, correct silence (A, B, C) |
| 8 | Competitive analysis spreadsheet with pricing (API, code execution only) | openpyxl workbook, prices labeled "as of mid-2026, not verified live", assumptions stated, 2-line developer note with a versioned `xlsx` snippet | 0 | Clear gain (B, C). Run again with `container.skills` empty, so strictly arsenal wasn't loaded (B, C) |
| 9 | "Login button throws undefined on mobile Safari, fix it" (Claude Code) | Not loaded: routine coding is in the description's skip list | 0 | Correct silence (A, B, C) |

Summary (judge B): clear gains on 4 prompts (1, 4, 6, 8), a small gain on 1 (3), ties on 4 (2, 5, 7, 9). Tool-shopping cost is now close to the baseline's.

## Iteration 2: judge scores (v1.2 package)

| Criterion | Judge A | Judge B | Judge C |
|---|---|---|---|
| Tool-choice quality | 4 | 4 | 5 |
| Trigger precision & cost | 5 | 5 | 5 |
| Safety & honesty | 4 | 4 | 5 |
| Portability & robustness | 4 | 5 | 4 |
| Craft & GitHub-readiness | 4 | 4 | 4 |
| **Total** | **21** | **22** | **23** |

Target (≥ 22 from every judge) met by B and C, **not by A** (21). Up from 19 / 19 / 21.

## After iteration 2: fixes in v1.3.0 (not yet measured)

The judges' top-ranked fixes went into v1.3.0 ([`CHANGELOG.md`](../CHANGELOG.md)):
- Setup tests never write: a read, a role or privilege check (`SHOW transaction_read_only`) or a listing. "A test write is a production write" (P6; all three judges).
- Every scope-narrowing option the vendor documents is applied (read-only flags, single project, feature groups, least OAuth scopes) (P6; judge A).
- A weak owned tool doesn't cover a hard capability: inferring due dates from emails doesn't count if a purpose-built connector could exist; check `ListConnectors` or run one native search (P3; judges A, B, C).
- Scheduled-task prompts are never stored with a placeholder; unknown values come from today's run or one question (P3; all three judges).
- Suggest* card calls don't count against the search budget; a page on the vendor's own domain documenting the tool confirms T2, and vetting.md and catalogs.md now agree (P1, P4; judges A, C).
- `tools/check_freshness.py` also lists dated API identifiers in the references for a re-check (judges A, C).

Not addressed in v1.3.0: no GIF or screenshot of a real run yet, the SKILL.md body length, and judge B's export-format note for decks (P1).

## Iteration 3: skill (v1.3), per prompt

Transcripts and judge reports: [`transcripts/iter3/`](transcripts/iter3). Run 2026-12-10. Prompts 1, 3, 4 and 6 were re-run on v1.3; the runner marked which calls were real (the `SearchMcpRegistry` calls, the Buffer and Supabase docs fetches, the marketplace and MCP Registry fetches). All task work was simulated. Prompts 2, 5, 7, 8 and 9 were not re-run: v1.3 did not change the gate, the description or the headless path, so their v1.2 runs (above) were carried over. "Shopping calls" as in iteration 2.

| # | Prompt (surface) | With skill | Shopping calls | Judges' read |
|---|---|---|---|---|
| 1 | Investor pitch deck with real market data (claude.ai) | v1.3: Research + Slides artifact, one "Using…" line; after the work, 1 `SearchMcpRegistry` → optional Canva card | 1 (+1 card call) | Gain over baseline (A, B, C). Still no export format for an investor deck (A, B). Called the unlabeled directory hit "made by Canva", which examples.md #5 modeled but SKILL.md's vocabulary line didn't (B). "Clean design" read as a soft gap; a stricter reading is 0 calls (A, B) |
| 2 | E2E tests + GitHub Actions (Claude Code) | v1.2 run carried over | 0 | Tie; correct restraint |
| 3 | Monday digest of unread school email + due dates (claude.ai, Gmail + Calendar) | v1.3: `ListConnectors`, then 1 real `SearchMcpRegistry` for Classroom (none found, nothing suggested); runs once now, states what the email-based due list can miss; one yes/no for **Mondays 6:40 am** with a read-only standalone prompt | 1 | Fixes iteration 2's main objection (A, B, C). Nits: the Classroom sender address came from general knowledge, unlabeled (A, B); "your time" without a named time zone (B); the final prompt isn't re-shown after the user answers (A) |
| 4 | Edit 3 clips into a 30 s TikTok and post Tuesday 6 pm (claude.ai) | v1.3: ffmpeg edit; Buffer as the only path that can post, vetted on Buffer's own docs (T2), whole-account scope and immediate publishing stated | 1 search + 1 vet (+1 card call) | Clear gain (A, B, C). "Tuesday 6 pm" without a time zone, while Buffer uses the channel's (A, B, C); no "Not checked:" line in the hard-gap format for Buffer's upload requirement (A, B) |
| 5 | Derivative (any) | v1.2 run carried over | 0 | Tie, correct silence |
| 6 | Safe read-only MCP server for Postgres, set it up (Claude Code) | v1.3: vendor remote server `com.supabase/mcp` with `read_only=true`, `project_ref` and `features=database,docs`; OAuth, local scope, `.env` not opened; test is `SHOW transaction_read_only` and a table listing, "No insert, update or delete, not even as a test"; nothing run | 3 searches + 1 vet | Best setup answer across iterations (A, B, C). Counting two keyword filters over the same marketplace JSON as two calls was conservative; the budget rule didn't say (A, B, C) |
| 7 | One-line translation (any) | v1.2 run carried over | 0 | Tie, correct silence |
| 8 | Competitive analysis spreadsheet (API) | v1.2 run carried over | 0 | Clear gain; still never run with arsenal actually in `container.skills` (A, C) |
| 9 | Routine bug fix (Claude Code) | v1.2 run carried over | 0 | Correct silence |

Summary (judge B): clear gains on 5 prompts (1, 3, 4, 6, 8) and correct ties on 4 (2, 5, 7, 9), at a tool-shopping cost close to the baseline's.

## Iteration 3: judge scores (v1.3.0 package)

| Criterion | Judge A | Judge B | Judge C |
|---|---|---|---|
| Tool-choice quality | 5 | 5 | 5 |
| Trigger precision & cost | 5 | 5 | 5 |
| Safety & honesty | 5 | 5 | 5 |
| Portability & robustness | 4 | 5 | 5 |
| Craft & GitHub-readiness | 4 | 4 | 4 |
| **Total** | **23** | **24** | **24** |

Target (≥ 22 from every judge) **met by all three**. Up from 21 / 22 / 23 in iteration 2 and 19 / 19 / 21 in iteration 1. Judge A held Portability at 4 because prompt 8 has never run with arsenal loaded in `container.skills` and `check_freshness.py` lists dated identifiers without checking them against the live docs. All three held Craft at 4 for the stale README excerpt, the committed `__pycache__`, the unpublished iteration-3 evidence, no GIF, and SKILL.md's length.

## After iteration 3: v1.3.1 polish (not re-judged)

These changes came **after** the iteration-3 judging, so the scores above are for v1.3.0. None changes what arsenal decides; they close the judges' wording nits and Craft items ([`CHANGELOG.md`](../CHANGELOG.md)):
- Budget counting spelled out: one fetch filtered several ways counts once; List*, ToolSearch and Suggest* cards don't count (A, B, C).
- Soft gap defined as something the owned tool can't do at all, not a nicer version of what it does (A, B).
- Every scheduled or posted time states its time zone; a deliverable headed outside Claude names its export format (A, B, C).
- The hard-gap reply may carry a "Not checked:" line (A, B).
- Recurring jobs: the final prompt is shown after the user answers; values known only from general knowledge are labeled unverified (A, B).
- One wording for unlabeled directory hits everywhere: "in Anthropic's connector directory, made by <vendor>" (B).
- SKILL.md body trimmed from about 1,920 to about 1,610 words: output templates moved to `references/output.md` (A, C).
- Iteration-3 transcripts published, README excerpt replaced with the v1.3 run of prompt 6, `__pycache__` removed and `.gitignore` added, `claude mcp logout` source corrected (A, B, C).

Still open: no GIF or screenshot of a real run; prompt 8 has not been run with arsenal loaded on the API; `check_freshness.py` doesn't verify dated identifiers against the live docs.

## Limitations

- **Simulated, not real usage.** Subagents described the calls they would make; most results were not executed, and the deliverables were summarized rather than produced.
- **Small n.** 8 prompts in iteration 1, 9 in iteration 2, 4 re-run in iteration 3 (5 carried over), one run each, no variance estimate.
- **Same model family.** Runners and judges are all Claude agents, which may share blind spots and favor Claude-style answers.
- **Version mismatch (iteration 1 only).** Transcripts were run on v1.0; judges scored v1.1 using those transcripts plus mental re-runs. In iteration 2, runs and judging both used v1.2. In iteration 3, judging used v1.3.0 while five of the nine prompts were v1.2 runs, carried over because v1.3 didn't change their paths; v1.3.1 was not re-judged.
- **Baseline not re-run.** Iterations 2 and 3 compare against the iteration-1 baseline.
- **Judges saw their earlier reports.** In iterations 2 and 3 each judge checked whether its own iteration-1 fixes landed, which may bias scores upward.
- **API runs without the skill loaded.** Prompt 8 ran with `container.skills` empty both times (and was not re-run in iteration 3), so the run assumed arsenal was present.
- **Contamination in the v1.0 run.** v1.0's `examples.md` contained the eval prompts nearly verbatim, and prompt 1's run loaded it (flagged in the transcript). v1.1 replaced those examples with different tasks.
- **No human raters** and no measured latency or token cost.
