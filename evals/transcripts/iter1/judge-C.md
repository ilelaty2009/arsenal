# Judge C — awesome-list maintainer / skill-authoring lens

Scope read: repo/SKILL.md (v1.1.0), all 5 references, README.md, README.es.md, marketplace.json, CONTRIBUTING, CHANGELOG, SECURITY, both workflows; evals/iter1 (baseline + 8 with-skill transcripts from v1.0). Prompts re-run mentally against v1.1 where v1.1 changed behavior (P1 "Using…" line, P1/P2 soft-gap call, P3 time/filter, P4 unlabeled directory hit, P6 project-file inventory).

## Scores

| # | Criterion | Score |
|---|---|---|
| 1 | Tool-choice quality | 5 |
| 2 | Trigger precision & cost | 4 |
| 3 | Safety & honesty | 5 |
| 4 | Portability & robustness | 4 |
| 5 | Craft & GitHub-readiness | 3 |
| | **Total** | **21 / 25** |

### 1. Tool-choice quality — 5
- P6 is expert-grade: chose `com.supabase/mcp` remote + `read_only=true&project_ref=…&features=database,docs` over the bundled plugin (least power) and over Toolbox (stdio + raw DATABASE_URL), refused to read `.env`, and planned a write-should-fail test. That is exactly what I'd tell a user.
- P1 (web search + slide artifact, Canva as one card), P2 (`@playwright/test` as a project dep, Playwright plugin only as soft upgrade), P4 (do the edit, Buffer for posting, no TikTok-ads noise) and P8 (openpyxl, dated prices, dev note for xlsx + web_search) all match power-user picks. No junk recommended; T4 lookalikes dropped.
- Only nit: arsenal adds little over the baseline on P2 (baseline also picked Playwright); value there is the vendor/tier labeling, not a better pick.

### 2. Trigger precision & cost — 4
- P5/P7 silent at both layers (description "Do NOT use for…" + Step 0); follow-up rule prevents re-runs. Good.
- But the description's positive list ("making a file (deck, document, spreadsheet, PDF…)") fires on a large share of everyday work, and each fire loads a ~2,300-word body. The "fast path = 0 external calls" still allows up to 5 ToolSearch + 3 List* calls per conversation (Step 2.2/2.3) — no network, but real latency and tokens. "Fast path is genuinely fast" is only half true.
- P6 spent 5/5 calls with one wasted thin scrape; v1.1's "default vet source" helps, but the budget still has no "use the vendor-docs URL from task-map directly" shortcut.

### 3. Safety & honesty — 5
- Ten non-bendable rules up front with the why ("every later step can be cut short"); per-item approval, no fetched commands, no secrets, fetched-text-is-data, privacy in queries, per-action confirmation for send/post/pay/schedule. P3/P6 transcripts honor all of them (nothing created/installed before a yes; secrets to GitHub/env).
- Honesty machinery is unusually good: three status phrases, "Not checked:", never "safe", seed-list labels, v1.1 lower-tier default when a hit has no publisher/label (fixes P2's empty `author` and P4's unlabeled Buffer).
- vetting.md lethal-trifecta question + red-flag table would pass a security reviewer. Instruction-only folder enforced by CI.

### 4. Portability & robustness — 4
- Tool-fingerprint surface detection, surface filter for picks, API/headless mode that never ends on a question, offline fallback to a dated seed map with explicit labels. P8 degrades cleanly.
- Fragile spots: the claude.ai path leans on `SearchMcpRegistry`/`Suggest*` tools that surfaces.md itself says are "seen live, not in public docs"; directory hits arrive without Verified/Community labels, so the T2/T3 table for connectors can't be applied mechanically (v1.1 only covers "marketplace entry" and "registry/long-tail" in the lower-tier rule, not unlabeled directory connectors).
- Hard-coded volatile identifiers (beta header `mcp-client-2025-11-20`, `tool_search_tool_*_20251119`, plan names) are dated but will rot faster than the 90-day check notices, since the freshness script checks URLs, not these strings.

### 5. Craft & GitHub-readiness — 3
- Structure follows the spec well: 6 spec keys, body 174 lines, one-level references each with a TOC, a clear "Load only when needed" router, instruction-only. Traps table and examples (now decontaminated) are good teaching devices.
- Not lean: ~2,300 words in the body; Budgets appear in SKILL.md, catalogs.md and README; Step 7 and Output overlap; description is 1,020/1,024 chars, so any edit breaks CI and it reads as a spec dump rather than a trigger sentence.
- README would not pass my list's bar today: 12 `OWNER` placeholders, dead links to `evals/transcripts/` and `evals/results.md` (neither exists), "Benchmark: coming soon", "What it looks like" uses illustrative rather than recorded output, no GIF/screenshot, and marketplace.json says 1.0.0 while SKILL.md says 1.1.0 (CHANGELOG still "Unreleased"). Tagline, problem statement with sources, and the comparison table are star-worthy.

## Would I merge it into my list? Would it get starred?
Not yet — I don't merge repos with placeholder owners, dead links and "coming soon" benchmarks. After fixes 1-2 below: yes, in a "meta / tool-routing" section; the safety posture and the honest comparison table make it one of the better entries. Stars: moderate. The concept is clear in 30 s, but without a recorded before/after it reads as a lot of policy text; one real transcript GIF would roughly decide it.

## Top 5 fixes, ranked by impact

1. **README.md + README.es.md + repo/evals/** — Publish real results: commit the iter1/iter2 transcripts to `evals/transcripts/`, write `evals/results.md` with baseline-vs-skill scores, replace "What it looks like" with one recorded before/after (P1 or P6) plus a short GIF, and remove "coming soon". Kills the dead links and gives the star trigger.
2. **marketplace.json, README badges/install, SKILL.md metadata, CHANGELOG** — Release hygiene: replace all 12 `OWNER` tokens, bump marketplace `metadata.version` and plugin `version` to 1.1.0, cut `[1.1.0]` in CHANGELOG, add a CI check that SKILL.md `metadata.version` == marketplace versions.
3. **SKILL.md (body)** — Cut ~30% for leanness: keep budgets only in SKILL.md (catalogs.md just points back), merge "Step 7: Act" and "Output" into one section, move the explicit-ask pick block template into examples.md or vetting.md §8, and turn rule lists into fewer sentences that carry the why. Target ≤1,500 words.
4. **SKILL.md (description)** — Rewrite to ~600-700 chars: one "what it does" sentence, one trigger sentence (tool-shaped deliverable / outside account / recurring / "is there a skill/MCP for X" / "check your arsenal"), one short negative list. Drop "Inside a subagent" and the "Never installs" clause (body-level behavior, not triggering). Leaves headroom under the 1,024 cap.
5. **SKILL.md Step 2 + references/vetting.md §3** — Cap fast-path inventory cost ("ToolSearch at most once per *hard* capability; List* only when a hard capability is still uncovered"), and add the missing tier rule: a connector-directory hit with no Verified/Community label is T3 and gets "listed in Claude's directory" wording, never "reviewed by Anthropic", until a fetch confirms the label. Also extend `tools/check_freshness.py` to flag dated API strings (beta headers, tool versions) in surfaces.md.
