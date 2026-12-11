# Security policy

arsenal is an instruction-only skill: it ships no scripts, hooks or binaries, and it is designed never to install, connect or run anything without the user's approval. It never runs commands copied from READMEs or web pages; the only commands it may run are ones it built from a vetted canonical name, shown to the user, after a yes for that exact command. Its risk is in what it **recommends**, so that is what this policy covers.

## Please report

- A recommendation of a malicious, typosquatted, lookalike or compromised skill, plugin, MCP server or connector.
- A task-map entry whose canonical name, source or tier is wrong.
- A prompt or fetched content that makes arsenal install, connect, run a command, ask for a secret, or skip a confirmation (prompt injection).
- arsenal running a command copied from fetched text, running any command without showing it and getting a yes for that exact command, or opening `.env`, key or credential files.
- arsenal calling a connector "Verified" or "reviewed by Anthropic" when no such label was shown.
- A way arsenal leaks private details into catalog or web search queries.
- Anything in the repo that looks like executable code inside `skills/`.

## How to report

Use GitHub's **private vulnerability reporting** on this repository (Security tab → "Report a vulnerability"). Please do not open a public issue for an active malicious package; tell us privately so the entry can be removed first.

Include the surface, the prompt, what arsenal said or did, and links to the package or repository involved. We aim to acknowledge within 7 days and to ship a fix (usually a PATCH release that removes or re-tiers the entry) as fast as we can verify it.

If a third-party package is malicious, please also report it to its registry (npm, PyPI, the official MCP Registry) and, for directory connectors or official marketplace plugins, to Anthropic.

## Supported versions

Only the latest release is supported. Catalog data changes monthly; update before reporting a stale entry.

## Verifying what you install

The skill folder contains only Markdown. Before uploading it anywhere, you can check: `find skills -type f ! -name '*.md'` should print nothing.
