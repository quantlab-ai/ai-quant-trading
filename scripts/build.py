"""Builds everything readers see from data/*.yaml.

    python scripts/build.py            check the data and write README.md, catalog.json, llms.txt and site/
    python scripts/build.py --check    check the data only (exit 1 on any problem)
    python scripts/build.py --format   also rewrite every data file in the canonical layout

Writes:
  README.md          the list as GitHub shows it
  catalog.json       every entry as structured data, for scripts and AI tools
  llms.txt           the list in the llms.txt format (https://llmstxt.org), for language models
  site/index.html    the searchable site published on GitHub Pages
  site/catalog.json  a copy the site and anyone else can fetch
"""
from __future__ import annotations

import datetime as dt
import html
import json
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
SITE = ROOT / "site"

TITLE = "Quant Pantry"
HEADLINE = f"{TITLE}: tools, models and data for AI quant trading"
TAGLINE = "Build AI trading agents, test strategies and get market data, mostly for free"
SUMMARY = (
    "Tools, models, data and papers for trading with AI. Each one says what it does and what it costs, and four guides "
    "show how to put them together."
)
REPO_URL = "https://github.com/quantlab-ai/quant-pantry"  # set when the repository is published
SITE_URL = "https://quantlab-ai.github.io/quant-pantry/"

PRICES = ("open-source", "free", "freemium", "paid")
LEVELS = ("beginner", "intermediate", "advanced")
ENTRY_KEYS = ("name", "url", "sub", "desc", "price", "level", "ai", "pick", "repo", "year", "author")
SECTION_KEYS = ("id", "title", "order", "intro", "subsections", "entries")
MAX_DESC = 160


# ---------------------------------------------------------------- loading and checking

def load_sections() -> list[dict]:
    sections = []
    for path in sorted(DATA.glob("*.yaml")):
        if path.name == "paths.yaml":
            continue
        doc = yaml.safe_load(path.read_text()) or {}
        doc["_file"] = path.name
        sections.append(doc)
    return sorted(sections, key=lambda s: s.get("order", 99))


def load_paths() -> list[dict]:
    path = DATA / "paths.yaml"
    if not path.exists():
        return []
    return (yaml.safe_load(path.read_text()) or {}).get("paths", [])


def load_starters() -> list[dict]:
    path = DATA / "paths.yaml"
    if not path.exists():
        return []
    return (yaml.safe_load(path.read_text()) or {}).get("starters", [])


def load_meta() -> dict:
    path = DATA / "meta.json"
    return json.loads(path.read_text()) if path.exists() else {"links": {}, "repos": {}}


def problems(sections: list[dict], paths: list[dict]) -> list[str]:
    out: list[str] = []
    names: dict[str, str] = {}
    urls: dict[str, str] = {}
    ids = set()
    for s in sections:
        where = s["_file"]
        for key in ("id", "title", "order", "intro", "subsections", "entries"):
            if key not in s:
                out.append(f"{where}: missing `{key}`")
        if s.get("id") in ids:
            out.append(f"{where}: section id `{s.get('id')}` used twice")
        ids.add(s.get("id"))
        subs = s.get("subsections") or []
        picks = 0
        for i, e in enumerate(s.get("entries") or []):
            at = f"{where} entry {i + 1} ({e.get('name', '?')})"
            for key in ("name", "url", "sub", "desc", "price"):
                if not e.get(key):
                    out.append(f"{at}: missing `{key}`")
            unknown = set(e) - set(ENTRY_KEYS)
            if unknown:
                out.append(f"{at}: unknown keys {sorted(unknown)}")
            if e.get("sub") and e["sub"] not in subs:
                out.append(f"{at}: subsection `{e['sub']}` is not listed in `subsections`")
            if e.get("price") and e["price"] not in PRICES:
                out.append(f"{at}: price must be one of {PRICES}")
            if e.get("level") and e["level"] not in LEVELS:
                out.append(f"{at}: level must be one of {LEVELS}")
            desc = str(e.get("desc", ""))
            if len(desc) > MAX_DESC:
                out.append(f"{at}: description is {len(desc)} characters (max {MAX_DESC})")
            url = str(e.get("url", ""))
            if url and not url.startswith("https://"):
                out.append(f"{at}: URL must start with https://")
            if re.search(r"[?&](utm_|ref=|affiliate|aff=|tag=)", url):
                out.append(f"{at}: URL carries a tracking or affiliate parameter")
            if e.get("repo") and not re.fullmatch(r"[\w.-]+/[\w.-]+", str(e["repo"])):
                out.append(f"{at}: repo must be owner/name")
            key = norm_url(url)
            if key in urls:
                out.append(f"{at}: same URL as {urls[key]}")
            urls[key] = at
            low = str(e.get("name", "")).lower()
            if low in names:
                out.append(f"{at}: same name as {names[low]}")
            names[low] = at
            picks += bool(e.get("pick"))
        if s.get("entries") and not 3 <= picks <= 5:
            out.append(f"{where}: {picks} top picks (want 3 to 5)")
    for p in paths:
        for step in p.get("steps", []):
            for item in step.get("items", []):
                if str(item).lower() not in names:
                    out.append(f"paths.yaml: `{p.get('id')}` names `{item}`, which is not on the list")
    for st in load_starters():
        if str(st.get("use", "")).lower() not in names:
            out.append(f"paths.yaml: starter `{st.get('want')}` names `{st.get('use')}`, which is not on the list")
    return out


def norm_url(url: str) -> str:
    return re.sub(r"^https?://(www\.)?", "", url).rstrip("/").lower()


# ---------------------------------------------------------------- helpers

def anchor(text: str) -> str:
    """The anchor GitHub gives a heading."""
    a = text.strip().lower()
    a = re.sub(r"[^\w\- ]", "", a)
    return a.replace(" ", "-")


def entry_id(section: dict, e: dict) -> str:
    return f"{section['id']}/{re.sub(r'[^a-z0-9]+', '-', e['name'].lower()).strip('-')}"


def stars_label(n: int | None) -> str:
    if not n:
        return ""
    return f"{n / 1000:.1f}k".replace(".0k", "k") if n >= 1000 else str(n)


def enriched(sections: list[dict], meta: dict) -> list[dict]:
    """Every entry, flattened, with its section and the refreshed repository facts."""
    rows = []
    for s in sections:
        for e in s.get("entries") or []:
            r = dict(e)
            r["id"] = entry_id(s, e)
            r["section"] = s["id"]
            r["section_title"] = s["title"]
            facts = meta.get("repos", {}).get(e.get("repo") or "", {})
            r["stars"] = facts.get("stars")
            r["pushed"] = facts.get("pushed")
            link = meta.get("links", {}).get(e["url"], {})
            r["checked"] = link.get("checked")
            rows.append(r)
    return rows


def tags(e: dict) -> str:
    bits = [e["price"]]
    if e.get("ai"):
        bits.append("AI")
    if e.get("level"):
        bits.append(e["level"])
    return " ".join(f"`{b}`" for b in bits)


def line(e: dict, stars: int | None) -> str:
    who = []
    if e.get("author"):
        who.append(str(e["author"]))
    if e.get("year"):
        who.append(str(e["year"]))
    byline = f" ({', '.join(who)})" if who else ""
    star = f" ★ {stars_label(stars)}" if stars else ""
    return f"- [{e['name']}]({e['url']}){byline} - {e['desc']} {tags(e)}{star}"


# ---------------------------------------------------------------- README

def readme(sections: list[dict], paths: list[dict], rows: list[dict], today: str) -> str:
    by_name = {r["name"]: r for r in rows}
    stars = {r["id"]: r["stars"] for r in rows}
    total = len(rows)
    free = sum(1 for r in rows if r["price"] in ("open-source", "free"))
    out = [
        f"# {HEADLINE}",
        "",
        f"**{TAGLINE}.**",
        "",
        f"{SUMMARY} {free} of the {total} are free or open source.",
        "",
        f"**[Search and filter the full list]({SITE_URL})** · [Step-by-step guides](#step-by-step-guides) · "
        "[Suggest something](../../issues/new/choose)",
        "",
        "## Tools from this list, tested",
        "",
        "[**4 AI trading tools bet on Bitcoin for 30 days**](experiments/kalshi-bitcoin): Kronos, TimesFM, Chronos and "
        "TradingAgents each got $1,000 of paper money to bet against Kalshi. One went broke on day 12. Code included.",
        "",
        "## Start here",
        "",
        "| I want to... | Use | Why this one |",
        "| --- | --- | --- |",
    ]
    for st in load_starters():
        out.append(f"| {st['want']} | [{st['use']}]({by_name[st['use']]['url']}) | {st['why']} |")
    out.append("")

    if paths:
        out += ["## Step-by-step guides", "", "What to use and in what order.", ""]
        for p in paths:
            out += ["<details>", f"<summary><b>{html.escape(p['title'])}</b></summary>", "", p["who"], ""]
            for n, step in enumerate(p["steps"], 1):
                items = ", ".join(f"[{i}]({by_name[i]['url']})" for i in step.get("items", []) if i in by_name)
                out.append(f"{n}. **{step['title']}.** {step['note']}" + (f" {items}." if items else ""))
            out += ["", "</details>", ""]

    out += ["## The full list", ""]
    for s in sections:
        out.append(f"- [{s['title']}](#{anchor(s['title'])})")
    out += ["", f"Links, stars and activity are rechecked every Sunday. Last updated {today}.", ""]

    for s in sections:
        out += [f"## {s['title']}", "", s["intro"], ""]
        picks = [e for e in s["entries"] if e.get("pick")]
        if picks:
            out.append("**Top picks**")
            out.append("")
            for e in picks:
                out.append(line(e, stars[entry_id(s, e)]))
            out.append("")
        for sub in s["subsections"]:
            entries = [e for e in s["entries"] if e["sub"] == sub and not e.get("pick")]
            if not entries and not any(e["sub"] == sub for e in s["entries"]):
                continue
            out += [f"### {sub}", ""]
            if not entries:
                out += ["See the top picks above.", ""]
                continue
            for e in entries:
                out.append(line(e, stars[entry_id(s, e)]))
            out.append("")

    out += [
        "## Contributing",
        "",
        "Suggest a resource with the [form](../../issues/new/choose), or edit the YAML in [`data/`](data) and open a "
        "pull request: the README, the site and the catalog are generated from it. See [CONTRIBUTING.md](CONTRIBUTING.md) "
        "for what gets in.",
        "",
        "## License",
        "",
        "[CC0 1.0](LICENSE): to the extent possible under law, the authors have waived all copyright and related rights to "
        "this list.",
        "",
    ]
    return "\n".join(out)


# ---------------------------------------------------------------- catalog and llms.txt

def catalog(sections: list[dict], paths: list[dict], rows: list[dict], today: str) -> dict:
    keep = ("id", "name", "url", "section", "sub", "desc", "price", "level", "ai", "pick", "repo", "stars", "pushed",
            "year", "author", "checked")
    return {
        "title": TITLE,
        "description": f"{TAGLINE}. {SUMMARY}",
        "built": today,
        "count": len(rows),
        "sections": [{"id": s["id"], "title": s["title"], "intro": s["intro"], "subsections": s["subsections"]}
                     for s in sections],
        "paths": paths,
        "entries": [{k: r[k] for k in keep if r.get(k) not in (None, "", False)} for r in rows],
    }


def llms(sections: list[dict], paths: list[dict], today: str) -> str:
    out = [f"# {TITLE}", "", f"> {TAGLINE}. {SUMMARY} Built {today}.", ""]
    out += ["Each line: name, link, what it is, then price and tags. Top picks are marked. The same data as JSON is in "
            "catalog.json.", ""]
    if paths:
        out += ["## Start here", ""]
        for p in paths:
            steps = "; ".join(f"{n}. {st['title']} ({', '.join(st.get('items', []))})" for n, st in enumerate(p["steps"], 1))
            out.append(f"- {p['title']}: {p['who']} Steps: {steps}")
        out.append("")
    for s in sections:
        out += [f"## {s['title']}", "", s["intro"], ""]
        for sub in s["subsections"]:
            entries = [e for e in s["entries"] if e["sub"] == sub]
            if not entries:
                continue
            out += [f"### {sub}", ""]
            for e in entries:
                flags = [e["price"]] + (["AI"] if e.get("ai") else []) + ([e["level"]] if e.get("level") else [])
                flags += ["top pick"] if e.get("pick") else []
                out.append(f"- [{e['name']}]({e['url']}): {e['desc']} [{', '.join(flags)}]")
            out.append("")
    return "\n".join(out)


# ---------------------------------------------------------------- site

def site(cat: dict) -> str:
    template = (ROOT / "scripts" / "site.html").read_text()
    payload = json.dumps(cat, ensure_ascii=False).replace("</", "<\\/")
    return (template
            .replace("{{TITLE}}", html.escape(TITLE))
            .replace("{{HEADLINE}}", html.escape(HEADLINE))
            .replace("{{TAGLINE}}", html.escape(TAGLINE))
            .replace("{{SUMMARY}}", html.escape(SUMMARY))
            .replace("{{COUNT}}", str(cat["count"]))
            .replace("{{BUILT}}", cat["built"])
            .replace("{{REPO_URL}}", REPO_URL)
            .replace("{{SITE_URL}}", SITE_URL)
            .replace("{{DATA}}", payload))


# ---------------------------------------------------------------- format

def canonical(section: dict) -> str:
    doc = {k: section[k] for k in SECTION_KEYS if k in section}
    doc["entries"] = [{k: e[k] for k in ENTRY_KEYS if k in e and e[k] not in (None, "", False)} for e in section["entries"]]
    return yaml.safe_dump(doc, sort_keys=False, allow_unicode=True, width=120)


def main() -> int:
    sections = load_sections()
    paths = load_paths()
    found = problems(sections, paths)
    if found:
        print("\n".join(found))
        print(f"\n{len(found)} problem(s)")
        return 1
    if "--check" in sys.argv:
        print(f"ok: {sum(len(s['entries']) for s in sections)} entries in {len(sections)} sections")
        return 0
    if "--format" in sys.argv:
        for s in sections:
            (DATA / s["_file"]).write_text(canonical(s))
    today = dt.date.today().isoformat()
    rows = enriched(sections, load_meta())
    cat = catalog(sections, paths, rows, today)
    (ROOT / "README.md").write_text(readme(sections, paths, rows, today))
    (ROOT / "catalog.json").write_text(json.dumps(cat, ensure_ascii=False, indent=1) + "\n")
    (ROOT / "llms.txt").write_text(llms(sections, paths, today))
    SITE.mkdir(exist_ok=True)
    (SITE / "index.html").write_text(site(cat))
    (SITE / "catalog.json").write_text(json.dumps(cat, ensure_ascii=False) + "\n")
    (SITE / "llms.txt").write_text(llms(sections, paths, today))
    print(f"built: {len(rows)} entries in {len(sections)} sections, {len(paths)} paths")
    return 0


if __name__ == "__main__":
    sys.exit(main())
