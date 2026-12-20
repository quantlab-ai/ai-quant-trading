# Contributing

Suggestions are welcome and are read by a person, usually within a week.

## Two ways to suggest something

1. **The form (easiest).** Open a [suggestion](../../issues/new/choose). When a maintainer accepts it, a pull request
   adding it is opened automatically.
2. **A pull request.** Edit the right file in [`data/`](data) (one file per section; the format is in
   [`data/FORMAT.md`](data/FORMAT.md)) and open a pull request. Do not edit `README.md`, `catalog.json`, `llms.txt` or
   `site/`: they are generated from the data.

Check your change locally with:

```sh
pip install -r requirements.txt
python scripts/build.py --check
```

## What gets in

- **Useful for building quant work with AI**, or core infrastructure that AI quant work runs on (the traditional
  sections stay deliberately small).
- **Among the better options in its niche.** This list is curated, not exhaustive: a new entry should be one a reader
  would be glad to have been pointed to.
- **Live and current.** The link works, and a software project is maintained (a commit in the last two years) unless
  it is a recognised classic.
- **Described factually.** One sentence, at most 160 characters, saying what it is and who it is for. No "best",
  "powerful" or "ultimate". For freemium products, say what is free.
- **The canonical link.** HTTPS, the project's own site or repository, no tracking or affiliate parameters.
- **Honest about connections.** If you build, sell or are paid by what you suggest, say so in the suggestion.

## What does not

- Paid-only products with no meaningful free tier, unless they are the standard in their field.
- Affiliate links, link shorteners, pirated books.
- Courses or newsletters that are mostly promotion for something else.
- "AI trading bots" sold on claimed returns, signal-selling services, copy-trading and pump schemes.
- Interview preparation and career resources: this list is about tools, models and data.
- Duplicates: search the list first.

## Removals

A weekly job checks every link and repository and opens an issue listing anything dead, archived or abandoned. If you
spot something out of date sooner, open an issue or a pull request.
