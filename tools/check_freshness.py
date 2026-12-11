#!/usr/bin/env python3
"""Repo maintenance only (never shipped inside skills/): monthly freshness check.

1. Calls each catalog endpoint arsenal relies on and checks it still answers with the expected shape.
2. Checks every concrete URL in skills/arsenal/references/*.md still responds.
3. Flags task-map rows whose Verified date is older than --max-age days.
4. Lists dated API identifiers in the references (beta headers, versioned tool types such as
   `mcp-client-2025-11-20` or `tool_search_tool_bm25_20251119`) as "re-check" items: a URL check
   can't tell when the docs renamed them. Informational; does not change the exit code.

Prints a Markdown report to stdout. Exit code 1 if anything needs a human look.
Standard library only. Usage: python3 tools/check_freshness.py [--max-age 90] [--no-links]
"""
import argparse, concurrent.futures as cf, datetime as dt, json, pathlib, re, sys, urllib.error, urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
REFS = ROOT / "skills" / "arsenal" / "references"
UA = {"User-Agent": "arsenal-freshness-check (+repo maintenance)"}
RAW = "https://raw.githubusercontent.com/anthropics/{}/main/.claude-plugin/marketplace.json"

# (label, url, check) -- check returns True if the body has the expected shape
CATALOGS = [
    ("claude-plugins-official", RAW.format("claude-plugins-official"), lambda b: "plugins" in json.loads(b)),
    ("anthropics/skills", RAW.format("skills"), lambda b: "plugins" in json.loads(b)),
    ("knowledge-work-plugins", RAW.format("knowledge-work-plugins"), lambda b: "plugins" in json.loads(b)),
    ("claude-plugins-community", RAW.format("claude-plugins-community"), lambda b: "plugins" in json.loads(b)),
    ("MCP Registry v0.1", "https://registry.modelcontextprotocol.io/v0.1/servers?search=notion&version=latest&limit=5",
     lambda b: "servers" in json.loads(b)),
    ("skills.sh", "https://skills.sh/api/search?q=pdf", lambda b: "skills" in json.loads(b)),
    ("claude-plugins.dev skills", "https://claude-plugins.dev/api/skills?q=pdf&limit=5", lambda b: bool(json.loads(b))),
    ("claude-plugins.dev plugins", "https://claude-plugins.dev/api/plugins?q=github&limit=5", lambda b: bool(json.loads(b))),
    ("mcpservers.org", "https://mcpservers.org/.well-known/search?q=postgres", lambda b: len(b) > 50),
]
SKIP = ("<", "{", "$", "…", "localhost", "example.com", "registry.smithery.ai", "glama.ai/api",
        "api.pulsemcp.com", "api.github.com")
URL_RE = re.compile(r"https?://[^\s)`'\"|>\]]+")
CODE_RE = re.compile(r"`([^`]+)`")
DATED_RE = re.compile(r"[A-Za-z][\w.\-]*?[-_](20\d{2})-?(\d{2})-?(\d{2})(?![\d])")


def fetch(url, timeout, method="GET"):
    req = urllib.request.Request(url, headers=UA, method=method)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status, (r.read() if method == "GET" else b"")
    except urllib.error.HTTPError as e:
        return e.code, b""
    except Exception as e:  # DNS, TLS, timeout
        return f"error: {type(e).__name__}", b""


def check_catalog(item, timeout):
    label, url, ok = item
    status, body = fetch(url, timeout)
    try:
        shape = status == 200 and ok(body)
    except Exception:
        shape = False
    return label, url, status, shape


def check_link(url, timeout):
    status, _ = fetch(url, timeout, "HEAD")
    if status != 200:
        status, _ = fetch(url, timeout)
    return url, status


def stale_rows(max_age):
    today, out = dt.date.today(), []
    for line in (REFS / "task-map.md").read_text(encoding="utf-8").splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) < 3 or not cells[0].isdigit():
            continue
        m = re.fullmatch(r"(\d{4})-(\d{2})-(\d{2})", cells[-1])
        if not m:
            out.append((cells[0], cells[1], "no valid date"))
        elif (today - dt.date(*map(int, m.groups()))).days > max_age:
            out.append((cells[0], cells[1], cells[-1]))
    return out


def dated_identifiers():
    """(file, line, identifier, date) for dated API strings inside inline code in the references."""
    out = []
    for p in sorted(REFS.glob("*.md")):
        for n, line in enumerate(p.read_text(encoding="utf-8").splitlines(), 1):
            for span in CODE_RE.findall(line):
                if "://" in span:
                    continue
                for m in DATED_RE.finditer(span):
                    try:
                        d = dt.date(*map(int, m.groups()))
                    except ValueError:
                        continue
                    out.append((p.name, n, m.group(0), d))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--max-age", type=int, default=90)
    ap.add_argument("--timeout", type=float, default=15)
    ap.add_argument("--no-links", action="store_true", help="skip the per-URL check")
    a = ap.parse_args()
    problems = 0
    print(f"# Catalog freshness {dt.date.today():%Y-%m}\n")

    print("## Catalog endpoints\n\n| Source | Status | Shape OK |\n|---|---|---|")
    with cf.ThreadPoolExecutor(8) as ex:
        for label, url, status, shape in ex.map(lambda i: check_catalog(i, a.timeout), CATALOGS):
            problems += not shape
            print(f"| [{label}]({url}) | {status} | {'yes' if shape else '**NO**'} |")

    print(f"\n## Task-map rows older than {a.max_age} days\n")
    rows = stale_rows(a.max_age)
    problems += len(rows)
    print("\n".join(f"- [ ] Row {n} ({task}): verified {d}" for n, task, d in rows) or "None.")

    print("\n## Dated API identifiers to re-check\n")
    today = dt.date.today()
    ids = dated_identifiers()
    print("\n".join(f"- [ ] `{ident}` ({name}:{n}), dated {d}, {(today - d).days} days old: "
                    "confirm the linked docs still use it" for name, n, ident, d in ids) or "None found.")

    if not a.no_links:
        urls = sorted({u.rstrip(".,;:") for p in REFS.glob("*.md")
                       for u in URL_RE.findall(p.read_text(encoding="utf-8")) if not any(s in u for s in SKIP)})
        with cf.ThreadPoolExecutor(8) as ex:
            # 401/405/406 from an MCP endpoint means it is alive but wants a client or auth
            bad = [(u, s) for u, s in ex.map(lambda u: check_link(u, a.timeout), urls)
                   if s != 200 and not ("/mcp" in u and s in (401, 405, 406))]
        print(f"\n## Reference URLs ({len(urls)} checked, {len(bad)} need a look)\n")
        print("\n".join(f"- [ ] {u} -> {s}{' (may block bots: check by hand)' if s in (401, 403, 429) else ''}"
                        for u, s in bad) or "All answered 200.")
        problems += sum(1 for _, s in bad if s not in (401, 403, 429))

    print("\n---\nReview: update rows and `Verified` dates, re-tier anything that moved, note changes in CHANGELOG.md, "
          "tag a PATCH release.")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
