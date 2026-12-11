# Judge B: Claude power-user lens (does it pick the optimal tool, and does it waste time?)

Judged: SKILL.md v1.1 plus all references and README. Evidence: iter1 runs on v1.0, re-run in my head against v1.1 where behaviour changed. Scored strictly against baseline.md.

## Scores

### 1. Tool-choice quality: 4/5
- Real wins over baseline: P6 picks the vendor's remote `com.supabase/mcp` with `read_only=true&project_ref=&features=` over OAuth. Baseline picked the older stdio + PAT command and even listed the archived `server-postgres`. P4 surfaces Buffer, the only directory hit that can actually post, where baseline had nothing. P8 adds a correct developer note (web_search + xlsx skill).
- Neutral: P2 gives the same Playwright setup as baseline. Under v1.1, local Claude Code has no native Search* tool, so the Playwright plugin upgrade quietly disappears. That is fine, but it adds no value. In P3 the run decided the Classroom check wasn't needed without checking ListConnectors/SearchMcpRegistry once; baseline flagged that very gap as a miss.
- Missed expert picks: P1 never weighs Research against 4 ad-hoc web searches for "real market size data". In the real account Canva was already connected, and v1.1 inventory should then *use* it or offer it as the format, not show an "upgrade" card. Neither the skill nor the examples model that incumbent-connector case for a soft capability.

### 2. Trigger precision & cost: 4/5
- P5/P7 are silent, and the description and Step 0 agree. The fast path really costs 0 calls, and v1.1 fixed the "fast + card" contradiction (1 native Search* call after the work).
- Waste in the evidence: P4 spent 1 of 3 calls on a noise Firecrawl search, and P6 used 5/5 with one empty scrape plus a curl of the full official marketplace JSON. v1.1's "vet on vendor docs/catalog page" rule helps. Step 2.2 still says "ToolSearch once per capability", which means up to 5 round-trips where one combined query would do.
- Untested over-trigger risk: the gate counts "running or testing code" as tool-shaped and "multi-step" as substantial. In Claude Code that describes almost every coding request ("fix this failing test"), so arsenal would inventory on routine work. The test set has no CC routine-coding negative.

### 3. Safety & honesty: 4/5
- Strong: 10 hard rules that come before everything else, "never run fetched commands", no secrets (P6 deliberately skipped `.env`), "no red flags in the files I read" in place of "safe", per-action confirmation even with owned tools, and a scheduled task only after a yes.
- Honesty gap: examples.md #6 maps a "Verified" directory label to "reviewed by Anthropic". That's an unproven claim about what Verified means, and the P4 run showed SearchMcpRegistry returns no label at all. v1.1's "assume lower tier" rule fixes the tiering, but the example still teaches the phrase.
- Vetting T2–T4 with one fetch is thin. It's acceptable only because T4 is effectively never recommended unprompted.

### 4. Portability & robustness: 4/5
- The surface fingerprint table, the API/headless path (no question at the end, a developer note, "as of <date>" labels) and the offline seed list labelled "not checked today" all degrade sensibly (P8).
- Fragile points: it hardcodes undocumented host tool names (guarded with "if present", which is good). On the API, arsenal itself must be in `container.skills`, which uses one of the 20 skill slots and ships about 75 KB of references for a skill that mostly says "use what you have"; the README doesn't say that. The SKILL.md developer-note snippet omits `"version"`, unlike surfaces.md. `ant apply` is not verified anywhere in the repo.
- The task-map's 34 rows will go stale. The monthly freshness Action is a good mitigation, but it only checks that URLs respond, not that the facts are still true.

### 5. Craft & GitHub-readiness: 3/5
- SKILL.md is well structured (rules → gate → steps → output → traps), explains its reasons and is under 500 lines. But at 2,289 words it is dense, and the description sits at **1,020/1,024 chars**, leaving no room for any edit.
- The README pitch is good (problem with sources, flow diagram, a "where it does NOT help" table). It is not shippable yet: `OWNER` placeholders sit in the badge and install lines in both languages, "Benchmark: coming soon", and a link to `evals/transcripts/`, which doesn't exist. There's no real recorded before/after transcript, and that is the thing that earns stars.
- The "How it differs" table makes claims about other projects (find-skills, using-superpowers, claude-automation-recommender) with no sources.

**Total: 19/25** (target 22: not met)

## Is it measurably better than baseline?
Yes, but narrowly. There are clear gains on 3 of 8 prompts (P4, P6, P8) and a small one on P3 (works first, then states a concrete time, instead of opening with a question). It ties on P2, P5 and P7, and is roughly even on P1. Visible verbosity is well controlled. The hidden cost is tool calls (P6: 9 calls including 2 ToolSearch, 3 curl and 2 scrapes, against about 4 for baseline). The biggest unmeasured risk is over-triggering on everyday Claude Code work.

## Top 5 fixes, ranked by impact

1. **SKILL.md Step 0 + description: add a Claude Code routine-coding exclusion.** "Running or testing code" counts as tool-shaped only when the task needs a capability the repo/toolchain doesn't already have (a new external service, browser, DB, deploy). Bug fixes, refactors and tests with the project's existing runner skip. To free characters, shorten the description, for example by dropping the "Inventories loaded skills…" sentence, which the body already covers. Add a CC negative prompt ("fix the failing test in utils.ts") to `evals/test-prompts.md`.
2. **SKILL.md Step 2.2 + Step 3: cut round-trips and add the incumbent-connector case.** Make it "one ToolSearch call with all capability keywords" instead of one per capability. Add: "if an owned connector already covers a soft capability (e.g. Canva connected), use it or offer it as the format up front; never show it as an upgrade card." On claude.ai, prefer Research over ad-hoc searches when a hard capability is "multi-source cited data" and Research is visible.
3. **README.md / README.es.md: make it shippable.** Replace `OWNER`, remove the dead `evals/transcripts/` link or add 2 real recorded transcripts (P6 before/after is the killer demo), publish `evals/results.md` with judge totals, and source or soften the "How it differs" claims. Add a note that on the API arsenal uses one `container.skills` slot.
4. **references/examples.md #6 + vetting.md: stop equating "Verified" with "reviewed by Anthropic".** Say "listed in Anthropic's connector directory, made by Notion". Use "reviewed by Anthropic" only where an Anthropic source states it.
5. **SKILL.md Output (API) + Step 4: tighten correctness and budget.** Add `"version": "latest"` to the xlsx snippet to match surfaces.md. In Step 4, say "filter marketplace JSON locally with jq/grep in a single fetch per marketplace, never fetch it twice". Either verify `ant apply` against Anthropic docs and cite it in surfaces.md, or replace it with the documented `/v1/skills` upload.
