# Judge B, iteration 3: Claude power-user lens (does it pick the optimal tool, and does it waste time?)

Judged: the v1.3.0 package (SKILL.md at about 1,960 words, the 5 references, README.md/README.es.md, CHANGELOG, evals/results.md). Evidence: v1.3 transcripts `iter3/with_skill_p1-3-4-6.md`; v1.2 transcripts `iter2/*.md` for the unchanged prompts (P2, P5, P7, P8, P9); `iter1/baseline.md`; my iteration-2 report. I checked one claim live: `claude mcp logout <name>` is real. code.claude.com/docs/en/mcp documents it as clearing stored OAuth credentials, and recommends running it before `claude mcp remove`, which does not revoke tokens at the server. So P6's Remove line is correct.

## Did my iteration-2 fixes land?

| # | Iter-2 fix | Status | Evidence |
|---|---|---|---|
| 1 | Setup test must not write | **Landed** | Rule 9 now says "A test write is a production write". The SKILL.md Setup bullet requires `SHOW transaction_read_only` or a SELECT. Also in vetting.md:103 and task-map row 18. The v1.3 P6 plan says: "No insert, update or delete, not even as a test." |
| 2 | A weak owned tool doesn't cover a hard capability (Classroom) | **Landed** | The inventory stop rule now names the email-guessing case. P3 ran ListConnectors plus one real `SearchMcpRegistry(["google classroom", …])`, found no Classroom connector, used Classroom notification emails plus Calendar, and stated the coverage limit to the user. examples.md case 8 generalizes it. |
| 3 | Publish iteration 2; API slot note; unify Supabase URL | **Mostly landed** | The Benchmark table shows 21/22/23 next to 19/19/21. results.md has an iteration-2 section, and the prompt-9 line is fixed. The API row says "1 of the 20 skill slots". The URL is unified on `/ai-tools/mcp`. **Not landed:** the README excerpt is still the v1.2 run that shows the `_arsenal_probe` write, with a "changed since" disclaimer. It was acceptable before a v1.3 run existed, but one exists now. |
| 4 | No placeholder in a stored prompt | **Landed** | SKILL.md: "Never store a prompt that still has a placeholder", and unknown values go into the same yes/no question. The bracket in P3 is a simulation artifact and is flagged as one. |
| 5 | Name the export format for a deck sent outside Claude | **Not landed** | results.md lists it as "not addressed". P1 still doesn't say PDF/PPTX. |

## Scores

### 1. Tool-choice quality: 5/5
- **P3 (my main iteration-2 objection) is fixed.** The run checked for a purpose-built source before settling. It then chose the best realistic proxy: Classroom notification emails from Classroom's own sender, plus Calendar events filtered by assignment keywords. It also told the user what this can miss ("an assignment that never sent you an email won't show up"). An expert would make the same pick.
- **P6 is now the best version yet:**
  - It uses the vendor remote server `com.supabase/mcp`.
  - It applies all three documented narrowings: `read_only=true`, `project_ref`, and `features=database,docs`.
  - It uses OAuth instead of `DATABASE_URL` and local scope, and runs a non-mutating test.
  - It gives a correct two-step removal (logout, then remove).
  - It suggests a dev branch or staging ref.
  - It correctly drops the T3 community plugin that wraps the same server.
- **P1, P4, P8 keep their gains:**
  - P1: Research plus a Slides artifact.
  - P4: Buffer as the only path that can post, vetted on buffer.com docs, with `customScheduled`/`dueAt` confirmed for TikTok.
  - P8: a versioned xlsx snippet in the developer note.
- **P2:** still correctly restrained.
- **Residual nits, not material to the picks:**
  - The deck's export format (PDF/PPTX for investors) is still unstated.
  - P1's Canva card rests on "clean design" counting as a soft gap, which the Slides artifact already covers. The real soft gap is brand templates. The runner chose the soft-gap reading and said so.

### 2. Trigger precision & cost: 5/5
- **Negatives:** P5, P7 and P9 (v1.2, unchanged triggers) stayed silent with zero calls. The description and gate are unchanged in substance.
- **Calls per prompt:**
  - P1: 1/1.
  - P3: 1 search, which is the price of fix 2 and worth it.
  - P4: 1 search plus 1 vet.
  - P6: 3 searches plus 1 vet, against 2 + 1 in v1.2.
- The P6 increase comes from counting two keyword filters over the same marketplace JSON as two calls. That's an ambiguity in the budget rule, not a waste.
- The fast path is still fast.
- **Nit:** SKILL.md should say that one fetch filtered for several keywords counts as 1 call, and that ListConnectors/ListSkills count as inventory, not budget. Two runners hit both questions in their self-notes.

### 3. Safety & honesty: 5/5
- **Every material iteration-2 issue is closed:**
  - No test writes.
  - No stored placeholders.
  - Scope narrowing is mandatory: SKILL.md §5 and the vetting "Setting up the pick" block.
- **P6 also states:**
  - that the OAuth grant covers the org, while `project_ref` limits only the tools;
  - the prompt-injection plus web-access risk (lethal trifecta), with approval kept on per query and results not sent anywhere;
  - Supabase's own warning against pointing it at production.
- P4 states Buffer's whole-account scope and immediate-publish capability before the card. Nothing is created without a yes.
- **Nits (none would fail a security review):**
  - **Directory-hit wording in P1.** It writes "made by Canva" for an unlabeled directory hit with no vendor fetch. P4 writes "in Anthropic's connector directory, made by Buffer". SKILL.md's vocabulary line prescribes the P4 form, but examples.md #5 models the P1 form, so the package contradicts itself.
  - **P3's Classroom sender address comes from memory.** It's correct, but under rule 5 it should be labeled.
  - **P4's "Tuesday 6 pm" has no time zone.** Buffer uses the channel's time zone.

### 4. Portability & robustness: 5/5
- **Unchanged strengths:**
  - FAST/DEEP/HEADLESS paths.
  - Native Search* on claude.ai (real in P1, P3, P4).
  - Marketplace JSON + MCP Registry + vendor docs on Claude Code (real in P6).
  - Developer note on the API.
  - A dated seed list offline.
  - `ant apply` and the 20-slot limit, now documented in the README.
- The freshness Action now also flags dated API identifiers.
- **Remaining caveat (test-design, not a skill defect):** P8 was never re-run with arsenal actually in `container.skills`.

### 5. Craft & GitHub-readiness: 4/5
- **Better:**
  - Benchmark and results.md are current through iteration 2, with an honest "v1.3 not yet measured".
  - The API install row is complete.
  - The CHANGELOG is exemplary: it maps each fix to the judge that raised it.
  - The references are consistent: vetting.md and catalogs.md agree on tiers, and the URL is unified.
- **What still stops a 5:**
  - **The README excerpt shows a defect, then apologizes for it.** The hero excerpt is the v1.2 P6 run, including the `create table _arsenal_probe` write the skill now forbids, followed by a "changed since this run" paragraph. Now that the v1.3 P6 transcript exists, it is a strictly better excerpt: `features=database,docs`, `SHOW transaction_read_only`, logout + remove. Swapping it is the single highest-leverage README edit.
  - **No iteration-3 numbers yet.** results.md says they will be added.
  - **SKILL.md grew to about 1,960 words** (from about 1,840). The Act section's Recurring and Setup bullets are dense, and the parenthetical in the inventory stop rule reads as a patch. Still within the spec and clear, but no longer lean.
  - **The vocabulary contradiction** between SKILL.md and examples.md #5 (see criterion 3).

**Total: 24/25** (up from 22; target 22 met)

## Is v1.3 measurably better than baseline?
Yes:
- **Clear gains on 5 prompts:** P1, P3 (now checks for Classroom and states coverage honestly), P4, P6 (safest and most narrowly scoped setup of any run), P8.
- **Correct ties on 4:** P2, P5, P7, P9.
- **Cost** is near baseline, with no over-triggering.

## Remaining fixes, ranked by impact

1. **Update the README/README.es excerpt and results.md.** Replace the excerpt with the v1.3 P6 run, verbatim and trimmed, and delete the "changed since this run" disclaimer. Add the iteration-3 per-prompt table and judge scores to results.md and the Benchmark table.
2. **Use one wording for unlabeled directory hits and settle the budget counting.**
   - Use "in Anthropic's connector directory, made by <vendor>" everywhere, including examples.md #5 and P1-style soft-gap cards, unless a vendor-domain fetch confirmed it.
   - Define a soft gap as something the owned tool can't do ("brand templates"), not something it already does ("clean design").
   - Add one line on counting: one catalog fetch filtered for several keywords = 1 call; ListConnectors/ListSkills/ListPlugins = inventory, not budget.
3. **Small output-completeness rules in SKILL.md §6.**
   - Any scheduled or posted time states its time zone (P3 "your time", P4 Buffer channel time zone).
   - The hard-gap format gets the same one-line "Not checked:" as pick blocks (P4: Buffer's video-upload requirement).
   - A deliverable meant to be sent outside Claude names its export format (investor deck → PDF/PPTX). This is still open from iteration 2.
