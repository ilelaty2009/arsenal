# Output templates

Load when writing a pick block, a setup plan, a scheduled task, an upgrade line or a headless note. `SKILL.md` §6 states the rules; this file shows the shapes. Fill every field from this session's tool results (rule 5): the names below are placeholders, not picks. Full worked cases are in `examples.md`.

## Contents

1. Owned tool: the "Using…" line
2. Soft gap: one upgrade
3. Hard gap: doable part, one question
4. Explicit ask: pick block
5. Setup task: pick, plan, test, one yes
6. Recurring job: run once, one yes/no, final prompt
7. Headless: developer note
8. Times, formats and wording

## 1. Owned tool

Only if the user probably didn't know you had it:
> Using Research for the market figures and the pptx skill for the file.

Otherwise say nothing about tools.

## 2. Soft gap

After the deliverable, 3 options, one line each, recommended first, with a card for the recommended one where it exists. A soft gap is something the owned tool can't do at all, not a nicer version of what it does. A scheduled or posted time states its time zone. Never pad: show fewer and say "only N passed the checks" if fewer qualify.
> Options to schedule it:
> 1. **Buffer** (Recommended; in Anthropic's connector directory, made by Buffer): schedules Tuesday 6 pm in your Buffer channel's time zone. [card]
> 2. **TikTok's own scheduler** (native to TikTok, free): set the time yourself when uploading.
> 3. **Reminder** (owned): I set a Tuesday 5:50 pm reminder and you post it by hand.

## 3. Hard gap

Do every part that doesn't need the missing tool, then the 3 options (recommended first; a fallback can be one of them) and one question. Add "Not checked:" when something the user will rely on wasn't verified.
> *(the doable part)*
> 1. **<Name>** (Recommended; in Anthropic's connector directory, made by <vendor>): <what it adds>. [card]
> 2. **<Alternative>**: <what it adds, trade-off>.
> 3. **<Fallback>**: <what you'd do without new tools>.
> Not checked: <what you didn't verify>.
> Which one should I use? The rest of the work is already done.

## 4. Explicit ask: pick block

3 blocks, best first, the first marked Recommended (fewer only if fewer pass the checks, and say so):
```
1. <Name> — <skill / plugin / connector / MCP server / native>
   Made by: <who> · Can access: <scopes> · Runs: <where>
   Why for this task: <one line>
   Cost: <free / paid / account needed>
   Status: <checked the source | only listed in a catalog | from arsenal's seed list, not checked today>
   Add: <card, or exact command or settings path, not run>   Remove: <how>
Not checked: <what you didn't verify>
```
On claude.ai and mobile, write the maker in plain words: "made by <vendor>" for the vendor's own plugin or server, "in Anthropic's connector directory, made by <vendor>" for a connector found through SearchMcpRegistry, "community-made, not reviewed by Anthropic" for T4. Tier codes (T2) are fine on Claude Code and the API.

## 5. Setup task

One pick block (scope already narrowed to every option the docs offer), then the plan, then one confirmation:
```
Plan:
1. You: <what the user does, e.g. paste a project slug; never a key or connection string>
2. Me, after your yes: <the exact command, built from the vendor's docs, local scope>
3. You: <sign in on the vendor's screen, e.g. /mcp → Authenticate>
4. Test, changing nothing: <SHOW transaction_read_only / a SELECT / list 5 items>. No insert, update or delete, not even as a test.
```
> <one confirmation question, e.g. "Paste the project ref; I'll show the filled-in command and run it only after your yes.">

## 6. Recurring job

1. Run it once now, read-only, so the user sees the output.
2. One yes/no that shows a specific time with its time zone (turn "every evening" into "every day at 8:10 pm your time" and say so) and the standalone prompt each run will use. Spell out filters ("school emails" = which senders or labels).
3. Fill unknown values from today's run (the senders that showed up). If one is still unknown, fold it into the same question ("Which address do your teachers write from?"). Never store a prompt with a placeholder.
4. Label values you know only from general knowledge (a service's sender address): "(from general knowledge, not checked)".
5. After the user answers, show the final prompt (or the exact substitution) before creating the task.

> Today's version: *(the output)*
> Want a scheduled task **every Monday at 6:40 am** (your time zone)? Each run starts fresh, so it would use:
> > <standalone prompt: what to search, which senders or labels, what to list, "Read only: do not send, label, archive or delete anything.">
> Yes / change the time?

## 7. Headless

The deliverable, never a closing question. Training-data facts are labeled "as of <date>, not verified live". End with at most 3 lines:
> **Note for the developer:** add `web_search` for live pricing; add `{"type": "anthropic", "skill_id": "xlsx"}` to `container.skills`.

## 8. Times, formats and wording

- Every scheduled or posted time states its time zone.
- A deliverable headed outside Claude names its export format (an investor deck → PDF or PPTX).
- "No red flags in the files I read", never "safe".
- A connector found through SearchMcpRegistry is "in Anthropic's connector directory, made by <vendor>", not "reviewed by Anthropic", unless a label says so.
