# Solution Notes

Generated on 2026-12-13 by the Daily Problem Solver pipeline.

## Problem

**fix(recovery): session_cap_split intake and apply-split must reuse legacy unmarked splits instead of duplicating**

## Problem Terminal-blocker intake offers `next_action: session_cap_split` for parents that were split before the helper wrote public markers. Such a split exists only as a brief-owner section ` -->` plus a native `blocked_by` edge, with no ` -->` marker. On that queue entry, following `reference/recovery-policy.md` literally (`recovery-policy-helper.sh apply-split`) files a duplicate split. `_rp_find_split` matches only the marker, so it misses the existing chain. Observed this pulse cycle: a m

| | |
|---|---|
| Source | GitHub Issues |
| Category | general |
| Original URL | https://github.com/marcusquinn/aidevops/issues/42846 |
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
