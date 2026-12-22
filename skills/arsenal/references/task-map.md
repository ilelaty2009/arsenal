# Task map: native-first paths and seed add-ons

Seeds, verified 2026-12. **Verify live before recommending.** A live catalog result beats any row here. Any row you show the user is labeled "from arsenal's seed list, not checked today" unless you re-checked it this session. Names are canonical (typosquat defense): if a search result spells it differently or comes from another publisher, treat it as a different, unvetted thing.

## Contents

1. How to use this file
2. Legend
3. The map (35 rows)
4. Sources (vendor domains)

---

## 1. How to use this file

- Read the **native-first** column first: most rows end there. Check the feature is visible in this session; otherwise say "if your plan has it".
- Use the **add-on** column for keywords and canonical names when searching, and as an offline fallback.
- The **gotcha** column holds the safety or honesty point for that task. Apply it even with owned tools.
- Rows older than 90 days are flagged by the repo's monthly freshness check. Do not trust an old row more than a live result.

## 2. Legend

Tiers: T0 native/owned · T1 Anthropic-made · T2 vendor-official · T3 reviewed community · T4 unreviewed (definitions in `vetting.md`).
Kinds: native · skill · plugin · connector (remote MCP, directory) · MCP (local or remote server).
Surfaces: Web = claude.ai web/desktop · Mob = mobile · Cw = Cowork · CC = Claude Code · API.
`cpo` = `@claude-plugins-official` (Claude Code install id suffix).

## 3. The map

| # | Task | Native-first path | Best add-on (tier, kind) | Surfaces | Gotcha | Verified |
|---|---|---|---|---|---|---|
| 1 | Research report (web) | Research mode; web search/fetch | Firecrawl (T2, plugin `firecrawl@cpo` / connector); Exa (T2, `exa@cpo`) | Native: all · plugins: CC · connectors: all | Native Research is enough for most reports; cite sources, label estimates | 2026-12-09 |
| 2 | Academic writing with citations | Research mode; Projects for the rubric and readings | Consensus, PubMed, Scite, Scholar Gateway connectors (T2, connector); `doc-coauthoring` skill (T1) | All | Never invent citations or DOIs; no official Zotero connector (community ones are T4) | 2026-12-09 |
| 3 | Slide deck | Slide-deck artifact or `pptx` skill (T1, built in on paid plans) | Canva (T2, connector or `canva@cpo`) for brand templates; Google Slides via Google Workspace connector | pptx: Web/CC/API · Canva: all | Do not make the user pick a format first; default native; if Canva is connected, name it in one line as you start, and work there when their brand or templates live in it; name the export format when it leaves Claude (investor deck → PDF or PPTX) | 2026-12-09 |
| 4 | Word / shareable document | Docs artifact or Claude Docs connector | `docx` skill (T1) for tracked changes, strict Word formatting | All | A file nobody asked for in a specific format is a doc, not Word | 2026-12-09 |
| 5 | Spreadsheet / financial model | Code execution + `xlsx` skill (T1) | `finance` plugin (T1, knowledge-work); Google Sheets / Microsoft 365 connectors (T2) | xlsx: Web/CC/API | Write formulas, not pasted values; date any figure from training data | 2026-12-09 |
| 6 | PDF processing | `pdf` skill (T1): extract, merge, split, fill forms, OCR | — | Web/CC/API | Scanned PDFs need OCR; say when text could not be read | 2026-12-09 |
| 7 | Data analysis / charts | Code execution + artifacts | `data` plugin (T1, knowledge-work); DuckDB skills (T2, `duckdb/duckdb-skills`); warehouse plugins (T2) | Native: all · plugins: CC/Cw | Show the query or code behind each number | 2026-12-09 |
| 8 | Web scraping / crawling | Web fetch for single pages | Firecrawl (T2); Bright Data (T2, `brightdata/skills`); Zyte (T2) | CC plugins · connectors: all | Respect site terms and robots rules; scraping + private data + send = trifecta | 2026-12-09 |
| 9 | Video editing / creation | Code execution (ffmpeg cuts, burned-in captions) where available: try, do not promise; script, hook, shot list natively | Remotion skills (T2, `remotion-dev/skills`); HyperFrames (T2, `heygen-com/hyperframes`); Canva (T2) for simple social video | Remotion/HyperFrames: CC or desktop with code execution | Frame-accurate editing belongs in Claude Code; chat cannot post to social apps | 2026-12-09 |
| 10 | Image / graphic design | Artifacts (SVG/HTML); `canvas-design`, `algorithmic-art` skills (T1) | Canva (T2, connector/plugin); Adobe for creativity (T2) | All (connectors) | Brand kits live in Canva; check it is connected before suggesting | 2026-12-09 |
| 11 | UI design → code | Screenshot or description + `frontend-design` (T1) | Figma (T2, connector / `figma@cpo`) | All · plugin: CC | Figma read access exposes the whole file the user shares | 2026-12-09 |
| 12 | Frontend / website build | `frontend-design` (T1, skill / `frontend-design@cpo`); `web-artifacts-builder` (T1) | Vercel (T2, `vercel@cpo`); Netlify plugin (T2) | CC · skill on Web | Deploy is a production write: confirm it | 2026-12-09 |
| 13 | Small app / tracker (non-dev) | Artifact app that stores data or connects to apps | Google Sheets via connector; Airtable / Supabase connectors (T2) for a real database | Web/Cw | Usually the native artifact is enough; say so | 2026-12-09 |
| 14 | End-to-end testing / QA | Bash + project test runner; `webapp-testing` skill (T1) if loaded | `@playwright/test` as a dev dependency (vendor: Microsoft); Playwright MCP (T2, `playwright@cpo`, npm `@playwright/mcp`) | CC | Test-user credentials go to CI secrets / env, never chat; `@playwright/test` is a project dependency, not a Claude tool | 2026-12-09 |
| 15 | Debugging (browser + prod errors) | Bash, logs, LSP plugins (T1) | `chrome-devtools-mcp@cpo` (T2, Google); Sentry (T2, `sentry@cpo`; remote `https://mcp.sentry.dev/mcp/<org>/<project>` locks it to one project) | CC | Production log access is private data; least scope. No read-only mode documented: test by listing issues, never by changing one | 2026-12-10 |
| 16 | Code review / security | `code-review`, `pr-review-toolkit`, `security-guidance` (T1, `@cpo`) | Semgrep (T2, `semgrep@cpo`); CodeRabbit (T2); Greptile (T2) | CC | T1 review ships with no extra account; vendors may need one | 2026-12-09 |
| 17 | Library / API docs lookup | Web fetch of official docs | Context7 (T2, Upstash: `context7@cpo`, npm `@upstash/context7-mcp`, remote `https://mcp.context7.com/mcp`) | CC; remote MCP anywhere | Typosquats exist (`context7-mcp-server`, forks): only `@upstash/context7-mcp` | 2026-12-09 |
| 18 | Database work (read-only) | Hand-written SQL the user runs; schema files in the repo | Supabase (T2, `com.supabase/mcp`, `https://mcp.supabase.com/mcp?read_only=true&project_ref=<ref>&features=database,docs`); Neon (T2, `com.neon/mcp`); Google MCP Toolbox (T2, `io.github.googleapis/mcp-toolbox`, `@toolbox-sdk/server --prebuilt=postgres`) | CC; Supabase also a connector | Read-only is enforced by a DB role or the vendor's read-only user, not by a server flag alone; test with a non-mutating check (`SHOW transaction_read_only`), never a write; connection strings via env / `${VAR}`, never chat | 2026-12-10 |
| 19 | Email & calendar | Gmail, Google Calendar connectors (T2) if connected | Microsoft 365 connector (T2); `productivity` plugin (T1) | All | Draft, do not send; each send needs a yes | 2026-12-09 |
| 20 | Files in cloud drives | Google Drive connector (T2) if connected | Microsoft 365 (T2); Dropbox/Box connectors (directory) | All | Search before asking the user to upload | 2026-12-09 |
| 21 | Project management | — | Linear (T2, `linear@cpo`); Atlassian (T2, `atlassian@cpo`); Asana (T2, `asana@cpo`); `product-management` plugin (T1) | All | Creating or closing tickets is a write: confirm | 2026-12-09 |
| 22 | Notes / knowledge base | Projects, memory | Notion (T2, `com.notion/mcp`, `https://mcp.notion.com/mcp`; plugin `notion@cpo`) | All | Notion access covers every page the user shares with it | 2026-12-09 |
| 23 | CRM / sales | — | HubSpot connector (T2); Salesforce (T2, `forcedotcom/sf-skills`); `sales` plugin (T1) | All / Cw | Contact data is personal data; least scope | 2026-12-09 |
| 24 | Social media content & scheduling | Captions, hooks, calendar as artifact; scheduled task for idea lists | Buffer (T2, connector `com.buffer/mcp`, `https://mcp.buffer.com/mcp`); Postiz (T2, `postiz@cpo`); `marketing` plugin (T1) | All · Postiz: CC | Posting is public: confirm every post; never auto-post; state the time zone of any scheduled post | 2026-12-09 |
| 25 | E-commerce / payments | — | Shopify connector + AI Toolkit (T2); Stripe (T2, `stripe@cpo`, `stripe/ai`); Mercado Pago (T2, LatAm); PayPal (T2) | All / CC | Money-moving actions need per-action confirmation; prefer test mode | 2026-12-09 |
| 26 | Logged-in websites / browser tasks | Connector if one exists → Claude in Chrome or built-in browser → computer use | Playwright MCP (T2) for headless repeatable scripts | Chrome: Web/desktop · Playwright: CC | High prompt-injection exposure: keep the user in the loop for purchases and posts | 2026-12-09 |
| 27 | Recurring / scheduled work | Scheduled tasks (claude.ai, Cowork, desktop); `/schedule` cloud tasks in CC | Zapier (T2, `zapier@cpo`) only for triggers outside Claude (form submitted, payment received) | Web/Cw/CC/desktop | Check existing scheduled tasks first; run once now; create it on a direct request, else one yes/no (details in SKILL.md section 6); turn a vague time into a concrete one and state it with its time zone; each run is a fresh session, so the prompt must stand alone and spell out every filter, with no placeholder; show the final prompt | 2026-12-09 |
| 28 | Memory / personal knowledge | Native memory and chat search; Projects; CLAUDE.md in CC | `claude-md-management` (T1); `remember` (T3, `Digital-Process-Tools/claude-remember`) | All / CC | Third-party memory stores data elsewhere; check retention | 2026-12-09 |
| 29 | Diagrams | Mermaid or SVG in artifacts | Mermaid Chart connector (T2); Miro (T2, `miroapp/miro-ai`); Excalidraw app (demo-grade) | All | Native is enough for one-off diagrams | 2026-12-09 |
| 30 | Math / computation | Code execution; inline reasoning for simple math (no arsenal) | Wolfram connector (T2); `math-olympiad`, `math-proof` (T1, CC) | All / CC | A single derivative never triggers arsenal | 2026-12-09 |
| 31 | Translation | Native | DeepL (T2, connector / MCP server) for whole formatted documents with glossaries | All | Short text never triggers arsenal | 2026-12-09 |
| 32 | Learning / tutoring | Native learning or explanatory styles; Projects | `learning-output-style`, `explanatory-output-style` (T1, CC); Coursera skills (T2, `coursera/skills`) | Web / CC | Make the learner do the reasoning when they asked to learn | 2026-12-09 |
| 33 | Building a new skill or MCP server | `skill-creator` (T1); `mcp-builder` (T1) | `plugin-dev`, `mcp-server-dev` (T1, `@cpo`); MCP Apps SDK skills (T2, `modelcontextprotocol/ext-apps`) | CC / Web (skills) | Building a small trusted tool beats installing an unvetted one | 2026-12-09 |
| 34 | Automation across many apps | Scheduled tasks + connected connectors | Zapier (T2); n8n (T2 for n8n's own `n8n-io/n8n`, self-hosted; community n8n MCP wrappers are T4) | All / CC | Do not pitch Zapier or n8n for jobs native scheduled tasks can do | 2026-12-09 |
| 35 | 3D model / printable object | 3D Builds artifact type, if listed (exports STEP, STL, 3MF) | — | Web/Cw | Simulated strength is not a physical test: say so before anyone relies on it | 2026-12-22 |

## 4. Sources (vendor domains)

Rows cite the vendor's own domain or the vendor's GitHub organization. Anthropic items: https://github.com/anthropics/skills, https://github.com/anthropics/claude-plugins-official, https://github.com/anthropics/knowledge-work-plugins.

1. https://support.claude.com/en/articles/11088861-use-research-on-claude · https://github.com/firecrawl/firecrawl-claude-plugin · https://exa.ai/docs/reference/exa-mcp
2. https://claude.com/marketplace/connectors/consensus · https://claude.com/marketplace/connectors/pubmed · https://claude.com/marketplace/connectors/scite
3. https://github.com/canva-sdks/canva-skills · https://www.canva.com
4. https://github.com/anthropics/skills
5. https://github.com/anthropics/knowledge-work-plugins
6. https://github.com/anthropics/skills
7. https://github.com/duckdb/duckdb-skills
8. https://github.com/brightdata/skills · https://github.com/zytedata/claude-skills
9. https://www.remotion.dev/docs/ai/skills · https://github.com/heygen-com/hyperframes
10. https://github.com/canva-sdks/canva-skills
11. https://github.com/figma/mcp-server-guide
12. https://github.com/vercel/vercel-plugin
13. https://support.claude.com/en/articles/17153992-what-are-artifacts-and-how-do-i-use-them
14. https://github.com/microsoft/playwright-mcp · https://www.npmjs.com/package/@playwright/test
15. https://github.com/ChromeDevTools/chrome-devtools-mcp · https://github.com/getsentry/plugin-claude · https://mcp.sentry.dev
16. https://github.com/semgrep/mcp-marketplace · https://github.com/coderabbitai/skills · https://www.greptile.com/docs/mcp-v2/overview
17. https://github.com/upstash/context7 · https://claude.com/marketplace/plugins/context7
18. https://supabase.com/docs/guides/ai-tools/mcp · https://github.com/neondatabase/agent-skills · https://github.com/googleapis/mcp-toolbox
19. https://claude.com/docs/connectors/directory
20. https://claude.com/docs/connectors/directory
21. https://github.com/atlassian/atlassian-mcp-server
22. https://github.com/makenotion/claude-code-notion-plugin
23. https://github.com/forcedotcom/sf-skills
24. https://developers.buffer.com/guides/integrations/mcp.html · https://postiz.com/agent
25. https://github.com/stripe/ai
26. https://support.claude.com/en/articles/12012173-get-started-with-claude-in-chrome · https://support.claude.com/en/articles/14128542-let-claude-use-your-computer-in-cowork
27. https://support.claude.com/en/articles/13854387-schedule-recurring-tasks-in-claude-cowork · https://code.claude.com/docs/en/routines · https://github.com/zapier/zapier-mcp
28. https://support.claude.com/en/articles/11817273-use-claude-s-chat-search-and-memory-to-build-on-previous-context
29. https://claude.com/marketplace/connectors/mermaid-chart · https://github.com/miroapp/miro-ai
30. https://www.wolfram.com/artificial-intelligence/mcp/cloud/wolfram-mcp-cloud/
31. https://developers.deepl.com/docs/getting-started/deepl-mcp-server
32. https://github.com/coursera/skills
33. https://github.com/modelcontextprotocol/ext-apps
34. https://github.com/n8n-io/n8n
35. https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6
