# Solution Notes

Generated on 2026-12-25 by the Daily Problem Solver pipeline.

## Problem

**[3.1] Follow-ups to reading files before the reply: restarts, storage down, voice notes counted twice**

## Why The second review of #486 (files read and saved before the reply) found the main fix sound and safe to release, with four follow-ups. Each was reproduced with a test: https://github.com/yangelides17/zoh-mvp-v3/pull/486 ## Serves #482 (one file pipeline, tracker 3.1): each file is read fully, understood once and found once. ## What's wrong and what should happen 1. **A file already read can be marked failed.** A text picked up after a restart downloads its file again. If that download fail

| | |
|---|---|
| Source | GitHub Issues |
| Category | automation |
| Original URL | https://github.com/yangelides17/zoh-mvp-v3/issues/506 |
| Selected because | Trending problem in automation category |

## What Was Generated

The pipeline classified this problem as **`file_organizer`** and generated the
following files:

| File | Lines | Role |
|------|-------|------|
| `README.md` | 23 | Usage documentation |
| `requirements.txt` | 1 | Python dependencies |
| `solution.py` | 79 | Solution source |

## Running It

```bash
python solution.py
```

Run a script with no arguments to see its usage instructions.

## How This Was Produced

1. **Scrape** - problems and trending posts were collected from Stack Overflow,
   Ask HN, GitHub issues, Hacker News, Reddit and Google Trends.
2. **Extract** - posts containing problem indicators were scored by engagement
   and source weight.
3. **Deduplicate** - the problem was compared against `data/solved_problems.json`
   by title similarity and keyword overlap.
4. **Generate** - keywords in the problem were matched to the `file_organizer`
   solution template, which produced the files listed above.

The generated code comes from a curated template selected by keyword matching,
not from a language model, so it addresses the problem's *category* rather than
its specific details. Review it before relying on it.
