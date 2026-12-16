# Solution Notes

Generated on 2026-12-17 by the Daily Problem Solver pipeline.

## Problem

**Link the source issue in public factory Slack run posts**

## Problem On `main`, a newly admitted factory run's public Slack thread root renders `Factory run `. Its progress card also renders the UUID. Someone following the channel cannot open the source issue from the run announcement. This regresses the private factory Slack root/card behavior, which carries the issue URL. The current public progress test asserts the UUID in the root, so it does not catch the regression. Relevant production paths: `apps/worker/src/curie_worker/factory_slack_progress.p

| | |
|---|---|
| Source | GitHub Issues |
| Category | general |
| Original URL | https://github.com/curie-eng/curie/issues/6341 |
| Selected because | Trending problem in general category |

## What Was Generated

The pipeline classified this problem as **`url_shortener`** and generated the
following files:

| File | Lines | Role |
|------|-------|------|
| `README.md` | 16 | Usage documentation |
| `main.py` | 68 | Solution source |
| `requirements.txt` | 3 | Python dependencies |

## Running It

```bash
pip install -r requirements.txt
python main.py
```

This starts a local web server on http://localhost:8000.

## How This Was Produced

1. **Scrape** - problems and trending posts were collected from Stack Overflow,
   Ask HN, GitHub issues, Hacker News, Reddit and Google Trends.
2. **Extract** - posts containing problem indicators were scored by engagement
   and source weight.
3. **Deduplicate** - the problem was compared against `data/solved_problems.json`
   by title similarity and keyword overlap.
4. **Generate** - keywords in the problem were matched to the `url_shortener`
   solution template, which produced the files listed above.

The generated code comes from a curated template selected by keyword matching,
not from a language model, so it addresses the problem's *category* rather than
its specific details. Review it before relying on it.
