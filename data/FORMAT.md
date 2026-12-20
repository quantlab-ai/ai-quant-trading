# Data format

Everything on the list lives in `data/*.yaml`, one file per section. `scripts/build.py` reads them and writes the
README, `catalog.json`, `llms.txt` and the site. Never edit the README by hand.

## A section file

```yaml
id: careers                      # short, lowercase, unique; used in anchors and the catalog
title: Careers and interviews
order: 2                         # position on the page
intro: One plain sentence saying what the section covers.
subsections:                     # in display order; every entry names one of these
  - Question banks and practice
  - Firm interview processes
entries:
  - name: Example Tool
    url: https://example.com/
    sub: Question banks and practice
    desc: What it is and what it is good for, in one factual sentence of at most 160 characters.
    price: free                  # open-source | free | freemium | paid
    level: beginner              # optional: beginner | intermediate | advanced
    ai: true                     # optional: true when the entry is an AI or LLM resource
    pick: true                   # optional: one of the section's top picks (3 to 5 per section)
    repo: owner/name             # optional: the GitHub repository, for stars and last-update dates
    year: 2004                   # optional: for books and papers, the year of the edition or paper
    author: Name                 # optional: for books and papers
```

## Rules for an entry

- **Live and current.** The URL answers today. A GitHub project is not archived and has had a commit in the last two
  years, unless it is a recognised classic (say why in the description).
- **The canonical URL.** The project's own site or repository, HTTPS, with no tracking or affiliate parameters.
- **Own words.** The description is written for this list: factual, specific, no marketing ("best", "powerful",
  "ultimate"), no copying another list's wording. Say what it is and who it is for.
- **Honest price.** `freemium` means a real free tier plus paid features; say in the description what is free when
  that is not obvious.
- **One entry per resource.** No duplicates across sections; put it where a reader would look first.
