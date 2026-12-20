"""Turns an accepted suggestion issue into an entry in data/<section>.yaml.

    python scripts/add_entry.py issue.md

Reads the body GitHub writes for the "Suggest a resource" form ("### Name", blank line, the answer, ...), appends the
entry to its section's file, and runs the checks. Exits 1 with the reason if the suggestion does not fit the format,
so the workflow can say so on the issue instead of opening a pull request.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build import DATA, canonical, load_paths, load_sections, problems  # noqa: E402

FIELDS = {"Name": "name", "Link": "url", "Section": "section", "Subsection": "sub", "One-line description": "desc",
          "Price": "price", "GitHub repository (optional)": "repo"}


def parse(body: str) -> dict:
    found = {}
    for heading, answer in re.findall(r"^### (.+?)\s*\n+(.*?)(?=^### |\Z)", body, flags=re.M | re.S):
        key = FIELDS.get(heading.strip())
        value = answer.strip()
        if key and value and value != "_No response_":
            found[key] = value
    return found


def main() -> int:
    form = parse(Path(sys.argv[1]).read_text())
    sections = load_sections()
    section = next((s for s in sections if s["title"] == form.get("section")), None)
    if not section:
        print(f"Unknown section: {form.get('section')!r}")
        return 1
    sub = next((x for x in section["subsections"] if x.lower() == form.get("sub", "").strip().lower()), None)
    if not sub:
        print(f"`{form.get('sub')}` is not a subsection of {section['title']}. Options: " + ", ".join(section["subsections"]))
        return 1
    entry = {"name": form["name"], "url": form["url"], "sub": sub, "desc": form["desc"], "price": form["price"]}
    if form.get("repo"):
        entry["repo"] = re.sub(r"^https?://github\.com/", "", form["repo"]).strip("/")
    section["entries"].append(entry)
    found = problems(sections, load_paths())
    if found:
        print("\n".join(found))
        return 1
    (DATA / section["_file"]).write_text(canonical(section))
    print(f"Added {entry['name']} to {section['title']} / {sub}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
