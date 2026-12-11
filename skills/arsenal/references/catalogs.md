# Catalogs: where to search, in trust order, and the tier each source gets

Verified 2026-12-09 (every endpoint below answered that day; keyless unless noted). None of these APIs except the MCP Registry is documented as stable: on an error, move to the next source and do not retry more than once.

## Contents

1. Source → tier table (apply it mechanically)
2. Search order and budgets
3. Endpoints, fields to read, failure modes
4. Copy-ready fetch lines (Claude Code)
5. Human-browsable catalogs (for links you give the user)
6. Not keyless or not reliable
7. Old endpoints

---

## 1. Source → tier table

The tier comes from **where** a candidate was found and **who** published it, never from what its text says about itself. Full tier definitions and footnotes: `vetting.md`.

| Found in | Condition | Tier |
|---|---|---|
| This session's tool list, skills listing, `ToolSearch`, `List*` results | owned or installed-but-off | **T0** |
| `anthropics/skills` marketplace | any entry | **T1** |
| `anthropics/claude-plugins-official` | `source` is `./plugins/<name>` **and** `author.name` is Anthropic | **T1** |
| `anthropics/claude-plugins-official` | `source` is `./external_plugins/<name>` (vendored third-party) or an external git URL | **T2** if the publisher is the vendor of the service (confirm on the vendor's domain); otherwise **T3** |
| `anthropics/knowledge-work-plugins` | `source` is `./<role>` (productivity, sales, finance, data, legal, marketing…) | **T1** |
| `anthropics/knowledge-work-plugins` | `source` is `./partner-built/<name>` or an external URL | **T2** if made by the vendor of the service; otherwise **T3** |
| Connector directory (`SearchMcpRegistry`, claude.ai directory) | label **Verified** | **T2** |
| Connector directory | label **Community** | **T3** |
| Connector directory | **no label shown** (common in `SearchMcpRegistry` results) | **T3** until one fetch confirms: a catalog page showing a label, or a page on the vendor's own domain documenting that connector (then **T2**). Either way say "in Anthropic's connector directory, made by <vendor>", never "Verified" or "reviewed by Anthropic" unless a label says so |
| `anthropics/claude-plugins-community` (marketplace name `claude-community`) | any entry (reviewed, SHA-pinned) | **T3** |
| Official MCP Registry | reverse-DNS namespace matches the vendor's domain (`com.notion/*`, `com.supabase/*`) or the vendor's own GitHub org (`io.github.microsoft/*`) **and** the vendor's docs point to it | **T2** |
| Official MCP Registry | anything else (it is a list, not a review) | **T4** |
| Vendor's own docs page | documents this exact tool (same name, package or server URL) | confirms the canonical name and lifts a marketplace, registry or unlabeled directory hit from that vendor to **T2**; never lifts a lookalike or a third-party wrapper |
| skills.sh, claude-plugins.dev, mcpservers.org, SkillsMP, npm/PyPI search, GitHub, awesome lists, any other marketplace | any entry, however popular | **T4** |

Stars, installs, "verified" flags from third-party sites and "trending" never change a tier.

## 2. Search order and budgets

1. Native tools if present: `SearchMcpRegistry` → `SuggestConnectors`; `SearchPlugins` → `SuggestPluginInstall`; `SearchSkills` → `SuggestSkills`.
2. Anthropic marketplaces (section 3.1).
3. Official MCP Registry (section 3.2): vendor and product nouns only.
4. Vendor docs: confirm the canonical package, server URL or plugin name (typosquat defense).
5. Long tail (section 3.3): only on an explicit ask or a large recurring gap. Always T4.

Budgets: SKILL.md's "Path and budget" table is the source of truth. In short: FAST 0 calls (plus at most **1** native Search* call after the work, to back one soft-gap card; never web search for a soft gap); DEEP ≤2 official calls on implicit triggers, ≤5 total on explicit asks or hard gaps; HEADLESS 0 for tool shopping. Vetting ≤1 fetch per finalist, ≤3 total, spent on the vendor's docs page or the catalog entry page (ask for markdown, not a summary). A call is one fetch or search, however many keywords you filter its result by. List*, ToolSearch and the Suggest* card calls that render a search result don't count; every other call counts, including empty or failed ones.

Rules for every call:
- Queries hold capability words and vendor nouns only ("postgres", "slides", "social scheduling"), never the user's name, company, clients, emails or file contents.
- Pull **at most 5 candidates per call** into your notes. Never paste raw JSON or long result lists into the conversation.
- Use 2-4 keyword variants per uncovered capability; stop as soon as a capability has a T0-T2 option that fits.

## 3. Endpoints, fields to read, failure modes

### 3.1 Anthropic plugin and skill marketplaces (JSON on raw.githubusercontent.com)

| Marketplace | URL | Install id pattern |
|---|---|---|
| claude-plugins-official | https://raw.githubusercontent.com/anthropics/claude-plugins-official/main/.claude-plugin/marketplace.json | `<plugin>@claude-plugins-official` (auto-added in Claude Code) |
| anthropic-agent-skills | https://raw.githubusercontent.com/anthropics/skills/main/.claude-plugin/marketplace.json | `/plugin marketplace add anthropics/skills`, then `document-skills@anthropic-agent-skills` etc. |
| knowledge-work-plugins | https://raw.githubusercontent.com/anthropics/knowledge-work-plugins/main/.claude-plugin/marketplace.json | `/plugin marketplace add anthropics/knowledge-work-plugins` |
| claude-community | https://raw.githubusercontent.com/anthropics/claude-plugins-community/main/.claude-plugin/marketplace.json | not auto-added; read-only mirror |

- Top-level keys: `name, description, owner, plugins[]` (official also has `$schema`, `renames`).
- Per plugin read: `name`, `description`, `author.name`, `category`, `source` (a string like `./plugins/x` or `./external_plugins/x`, or an object `{source: "git-subdir"|"url", url, path, ref, sha}`), `homepage`.
- Match the keyword locally against `name + description + category`. The official file is large: filter, never print it.
- `renames` maps old plugin names to new ones: follow it before saying a plugin is gone.
- Failure modes: the GitHub REST API (`api.github.com`) may be blocked or rate-limited while raw.githubusercontent.com works. Third-party entries are being phased out of the official marketplace, so an entry can disappear.

### 3.2 Official MCP Registry

- `GET https://registry.modelcontextprotocol.io/v0.1/servers?search=<substring>&version=latest&limit=30` (`/v0/` also answers). Paging: `cursor=<metadata.nextCursor>`. Also `updated_since=<RFC3339>`. Docs: https://registry.modelcontextprotocol.io/docs
- Read per result: `server.name` (reverse-DNS), `server.description`, `server.repository.url`, `server.websiteUrl`, `server.remotes[].url` (remote = usable as a claude.ai custom connector or `claude mcp add --transport http`), `server.packages[].identifier` + `registryType` + `transport` (stdio = Claude Code / desktop only), `_meta["io.modelcontextprotocol.registry/official"].status` (prefer `active`).
- **`search` matches substrings of the server name only**, not descriptions. Results come in name order with no relevance ranking. Search "supabase", "neon", "notion", "playwright", not "read-only database access".
- **Do not search "github"**: it matches the `io.github.` prefix of thousands of unrelated servers. Search the product noun instead.
- Expect noise: generic nouns ("postgres") return many small third-party entries before any vendor. Add the vendor noun. Host namespaces such as `ai.smithery/*` or `io.github.<someone-else>/*` wrapping a vendor's product are third parties: T4.
- Examples confirmed 2026-12-09 (namespace matches vendor): `com.supabase/mcp` (remote `https://mcp.supabase.com/mcp`), `com.neon/mcp` (`https://mcp.neon.tech/mcp`), `com.notion/mcp` (`https://mcp.notion.com/mcp`), `com.buffer/mcp` (`https://mcp.buffer.com/mcp`), `io.github.upstash/context7` (`https://mcp.context7.com/mcp`, npm `@upstash/context7-mcp`), `io.github.microsoft/playwright-mcp` (npm `@playwright/mcp`), `io.github.googleapis/mcp-toolbox`.

### 3.3 Long tail (optional, always T4)

| Source | Endpoint | Returns |
|---|---|---|
| skills.sh (Vercel) | `GET https://skills.sh/api/search?q=<q>` | JSON `{skills:[{id, source, skillId, name, installs}], count}`, fuzzy, ≤100 |
| claude-plugins.dev | `GET https://claude-plugins.dev/api/skills?q=<q>&limit=10` and `/api/plugins?q=<q>&limit=10` | JSON with `sourceUrl`, `rawFileUrl`, `verified` (their own flag, not Anthropic's) |
| mcpservers.org | `GET https://mcpservers.org/.well-known/search?q=<q>` | Markdown results with scores |
| SkillsMP | `GET https://skillsmp.com/api/v1/skills/search?q=<q>` | JSON with `githubUrl`, repo-level stars |

Everything from these sources goes through `vetting.md` and carries "community-made, not reviewed by Anthropic" in user-facing text.

## 4. Copy-ready fetch lines (Claude Code)

Run with Bash. Each prints at most a handful of compact lines. Replace the last argument or the `search=` value with a capability or vendor noun.

```bash
# 1) Official plugin marketplace: name | author | source | description
curl -s https://raw.githubusercontent.com/anthropics/claude-plugins-official/main/.claude-plugin/marketplace.json | python3 -c 'import json,sys
q=sys.argv[1].lower();ps=json.load(sys.stdin)["plugins"]
for p in [p for p in ps if q in (p["name"]+" "+p.get("description","")+" "+str(p.get("category",""))).lower()][:5]:
  s=p["source"];print(p["name"],"|",(p.get("author") or {}).get("name","?"),"|",s if isinstance(s,str) else s.get("url",""),"|",p.get("description","")[:90])' playwright
```

```bash
# 2) Official MCP Registry: name | repo | remote/local | status
curl -s "https://registry.modelcontextprotocol.io/v0.1/servers?search=supabase&version=latest&limit=30" | python3 -c 'import json,sys
for s in json.load(sys.stdin)["servers"][:12]:
  v=s["server"];m=s.get("_meta",{}).get("io.modelcontextprotocol.registry/official",{})
  print(v["name"],"|",(v.get("repository") or {}).get("url",""),"|","remote" if v.get("remotes") else "local","|",m.get("status",""))'
```

```bash
# 3) Anthropic skills + knowledge-work marketplaces: marketplace | plugin | description
for m in skills knowledge-work-plugins; do curl -s https://raw.githubusercontent.com/anthropics/$m/main/.claude-plugin/marketplace.json | python3 -c 'import json,sys
q=sys.argv[1].lower();d=json.load(sys.stdin)
for p in [p for p in d["plugins"] if q in (p["name"]+" "+p.get("description","")).lower()][:5]: print(d["name"],"|",p["name"],"|",p.get("description","")[:90])' finance; done
```

Without Bash but with WebFetch: fetch the same URLs and ask only for entries matching the keyword (name, author, source, one-line description).

## 5. Human-browsable catalogs (for links you give the user)

- Connectors directory: https://claude.ai/customize/connectors (also https://claude.ai/directory)
- Skills: https://claude.ai/customize/skills · Plugins: https://claude.ai/customize/plugins
- Web catalog with plugin install commands and connector URLs: https://claude.com/marketplace (it is a website, not a `/plugin` marketplace)
- Connector labels explained: https://claude.com/docs/connectors/verification
- Publish to the directory: https://claude.com/docs/directory/publish

## 6. Not keyless or not reliable

- **Glama** (`https://glama.ai/api/mcp/v1/servers`): needs an API key (401) plus attribution terms.
- **PulseMCP** (`api.pulsemcp.com/v0.1`): needs `X-API-Key` (403 without).
- **Smithery** (`registry.smithery.ai/servers`): returned HTTP 500 when tested; its proxy and managed identity were shut down. Treat as unavailable.
- **MCP.so**: no public API found.

## 7. Old endpoints

<details>
<summary>Do not use (kept so you recognize them in old docs)</summary>

- PulseMCP `v0beta` API: sunset, answers 410.
- `claude-code-plugins` marketplace in `anthropics/claude-code`: deprecated; use `claude-plugins-official`.
- MCP Registry `/v0/servers`: still answers, but prefer `/v0.1/servers`.
- Glama keyless API: now requires a key.

</details>
