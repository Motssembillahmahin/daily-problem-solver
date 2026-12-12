# Solution Notes

Generated on 2026-12-12 by the Daily Problem Solver pipeline.

## Problem

**Bug: after upgrading from 0.3.0, my graph is invisible inside any project and migrate cannot find it**

### What happens On 0.3.0 every project used one graph at `~/.selfgraph/default.kuzu`. After upgrading to main, I ran the CLI inside a project folder (a git repo under my home). SelfGraph does not see that file at all: - the default open tries to start a fresh HydraDB node for the project instead of raising `store_migration_required`, and it writes `migrated` into the new node folder even though the start failed; - `selfgraph migrate` says there is no graph, because it only looks for `~/.selfgra

| | |
|---|---|
| Source | GitHub Issues |
| Category | general |
| Original URL | https://github.com/hydra-db/selfgraph/issues/1208 |
| Selected because | Trending problem in general category |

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
