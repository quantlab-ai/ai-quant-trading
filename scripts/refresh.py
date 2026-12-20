"""The weekly check: every link, and every GitHub repository's stars, last push and archived state.

    python scripts/refresh.py              check everything, write data/meta.json and report.md
    GITHUB_TOKEN=... python scripts/refresh.py   (in CI; raises the GitHub API limit)

report.md lists what needs a person: links that fail twice in a row, archived repositories, and repositories with no
push in two years. The workflow opens or updates an issue with it. Nothing is removed automatically.
"""
from __future__ import annotations

import concurrent.futures as cf
import datetime as dt
import json
import os
import sys
import urllib.error
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build import DATA, ROOT, load_sections  # noqa: E402

UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36"
STALE_DAYS = 730
# Sites that refuse automated requests while working fine in a browser: a refusal from these is not a failure.
BOT_WALLS = {401, 403, 405, 429, 451, 999}
# Hosts that silently drop scripted requests but load in a browser (checked by hand); a timeout there is not a dead link.
SCRIPT_SILENT = ("fred.stlouisfed.org",)


def fetch(url: str) -> int:
    for method in ("HEAD", "GET"):
        req = urllib.request.Request(url, method=method, headers={"User-Agent": UA, "Accept": "text/html,*/*"})
        try:
            with urllib.request.urlopen(req, timeout=25) as r:
                return r.status
        except urllib.error.HTTPError as e:
            if method == "HEAD" and e.code in (403, 404, 405, 501):
                continue
            return e.code
        except Exception:
            if method == "GET":
                return 0
    return 0


def repo(name: str, token: str | None) -> dict:
    req = urllib.request.Request(f"https://api.github.com/repos/{name}", headers={
        "User-Agent": "ai-quant-trading-refresh", "Accept": "application/vnd.github+json",
        **({"Authorization": f"Bearer {token}"} if token else {}),
    })
    try:
        with urllib.request.urlopen(req, timeout=25) as r:
            d = json.load(r)
        return {"stars": d["stargazers_count"], "pushed": d["pushed_at"][:10], "archived": d["archived"],
                "moved": d["full_name"] if d["full_name"].lower() != name.lower() else None}
    except urllib.error.HTTPError as e:
        return {"error": e.code}
    except Exception as e:  # network trouble: keep what we had
        return {"error": str(e)[:80]}


def main() -> int:
    today = dt.date.today()
    token = os.environ.get("GITHUB_TOKEN")
    old = json.loads((DATA / "meta.json").read_text()) if (DATA / "meta.json").exists() else {"links": {}, "repos": {}}
    entries = [(s["title"], e) for s in load_sections() for e in s["entries"]]

    with cf.ThreadPoolExecutor(16) as pool:
        codes = dict(zip([e["url"] for _, e in entries], pool.map(fetch, [e["url"] for _, e in entries])))
    names = sorted({e["repo"] for _, e in entries if e.get("repo")})
    with cf.ThreadPoolExecutor(8) as pool:
        facts = dict(zip(names, pool.map(lambda n: repo(n, token), names)))

    links, repos, dead, walled, archived, stale, moved = {}, {}, [], [], [], [], []
    for title, e in entries:
        code = codes[e["url"]]
        prev = old["links"].get(e["url"], {})
        ok = 200 <= code < 400
        if not code and any(h in e["url"] for h in SCRIPT_SILENT):
            code = 999
        fails = 0 if ok or code in BOT_WALLS else prev.get("fails", 0) + 1
        links[e["url"]] = {"status": code, "checked": today.isoformat() if ok else prev.get("checked"), "fails": fails}
        if fails >= 2:
            dead.append(f"- [ ] **{e['name']}** ({title}): {e['url']} answered {code or 'no response'} twice in a row")
        elif code in BOT_WALLS:
            walled.append(f"- {e['name']}: {e['url']} ({code})")
    for name, f in facts.items():
        if "error" in f:
            repos[name] = old["repos"].get(name, {})
            if f["error"] == 404:
                dead.append(f"- [ ] **{name}**: the repository is gone (404)")
            continue
        repos[name] = {k: v for k, v in f.items() if v is not None}
        if f["archived"]:
            archived.append(f"- [ ] **{name}** is archived")
        elif (today - dt.date.fromisoformat(f["pushed"])).days > STALE_DAYS:
            stale.append(f"- [ ] **{name}**: last push {f['pushed']}")
        if f.get("moved"):
            moved.append(f"- [ ] **{name}** now lives at {f['moved']}")

    (DATA / "meta.json").write_text(json.dumps({"links": links, "repos": repos}, indent=1, sort_keys=True) + "\n")

    report = [f"# Weekly check, {today}", "", f"{len(entries)} links and {len(names)} repositories checked.", ""]
    for heading, rows in (("Dead links", dead), ("Archived", archived), ("No push in two years", stale),
                          ("Moved", moved)):
        if rows:
            report += [f"## {heading}", "", *rows, ""]
    if walled:
        report += ["<details><summary>Refused automated checks (usually fine in a browser)</summary>", "", *walled, "",
                   "</details>", ""]
    needs = bool(dead or archived or stale or moved)
    if not needs:
        report += ["Nothing needs attention."]
    (ROOT / "report.md").write_text("\n".join(report) + "\n")
    print("\n".join(report))
    # Tell the workflow whether to open an issue.
    if os.environ.get("GITHUB_OUTPUT"):
        with open(os.environ["GITHUB_OUTPUT"], "a") as fh:
            fh.write(f"needs_attention={'true' if needs else 'false'}\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
