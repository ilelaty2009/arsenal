# Output templates

Load when writing a pick block, a setup plan, a scheduled task, an upgrade line or a headless note. `SKILL.md` §6 states the rules; this file shows the shapes. Fill every field from this session's tool results (rule 5): the names below are placeholders, not picks. Full worked cases are in `examples.md`.

## Contents

1. Owned tool: the "Using…" line
2. Soft gap: one upgrade
3. Hard gap: doable part, one question
4. Explicit ask: pick block
5. Setup task: pick, plan, test, one yes
6. Recurring job: run once, create or ask, final prompt
7. Headless: developer note
8. Times, formats and wording

## 1. Owned tool

Only if the user probably didn't know you had it:
> Using Research for the market figures and the pptx skill for the file.

Otherwise say nothing about tools.

## 2. Soft gap

After the deliverable, at most one line and one step, with the card where one exists. A soft gap is something the owned tool can't do at all, not a nicer version of what it does. A scheduled or posted time states its time zone.
> Optional: **Buffer** (in Anthropic's connector directory, made by Buffer) could schedule this for Tuesday 6 pm in your Buffer channel's time zone. [card]

## 3. Hard gap

Do every part that doesn't need the missing tool, then one question with the tool and a fallback. Add "Not checked:" when something the user will rely on wasn't verified. If another skill or the user sets a closing format, it goes there, not in a second block (same for pick blocks).
> *(the doable part)*
> **<Name>** (in Anthropic's connector directory, made by <vendor>) would let me <what it adds>. [card]
> Not checked: <what you didn't verify>.
> Connect it, or <fallback> and I'll finish now?

## 4. Explicit ask: pick block

At most 3 blocks, best first:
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

1. List the user's scheduled tasks if a tool exists, then run the job once now, read-only, so the user sees the output. If a task already covers it, propose changing or resuming that one and stop here.
2. Write the standalone prompt each run will use. Spell out filters ("school emails" = which senders or labels). Turn "every evening" into a specific time with its time zone.
3. Fill unknown values from today's run (the senders that showed up). Never store a prompt with a placeholder.
4. Label values you know only from general knowledge (a service's sender address): "(from general knowledge, not checked)".
5. Create or ask, by `SKILL.md` §6.

**The user directly asked you to set it up and said how often** (the run changes nothing): create it, then report.
> Today's version: *(the output)*
> Scheduled for **every Monday at 6:40 am** (your time zone). Each run starts fresh and uses:
> > <standalone prompt: what to search, which senders or labels, what to list, "Read only: do not send, label, archive or delete anything.">
> Tell me if you want another time or filter.

**A wish, a question, your idea, a missing frequency or value, or a run that sends, posts, pays or changes something:** same block, but "Want a scheduled task…?" and one closing question that also covers the missing value ("Which address do your teachers write from?"). After the yes, create it and show the final prompt.

## 7. Headless

Also covers an unattended scheduled run in the app. The deliverable, never a closing question or card. Training-data facts are labeled "as of <date>, not verified live". On the API or SDK, end with at most 3 lines:
> **Note for the developer:** add `web_search` for live pricing; add `{"type": "anthropic", "skill_id": "xlsx"}` to `container.skills`.

## 8. Times, formats and wording

- Every scheduled or posted time states its time zone.
- A deliverable headed outside Claude names its export format (an investor deck → PDF or PPTX).
- "No red flags in the files I read", never "safe".
- A connector found through SearchMcpRegistry is "in Anthropic's connector directory, made by <vendor>", not "reviewed by Anthropic", unless a label says so.
