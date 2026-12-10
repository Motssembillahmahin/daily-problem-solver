# Solution Notes

Generated on 2026-12-10 by the Daily Problem Solver pipeline.

## Problem

**JSON Parse error: Unrecognized token '?' in React Native**

I am working on React Native project and I try to transform datas from a server to JSON . I have already done it on other projects, so I know how it works, but this time I have an error : " JSON Parse error: Unrecognized token '<' ". Here is my code : fetch('https://app.fr', { method: 'POST', headers: new Headers({ 'Content-Type': 'application/x-www-form-urlencoded', }), }) .then((response) => response.json()) When I do response.text() instead, I get a string which is a correct JSON format. So I

| | |
|---|---|
| Source | Stack Overflow |
| Category | mobile |
| Original URL | https://stackoverflow.com/questions/50084565/json-parse-error-unrecognized-token-in-react-native |
| Selected because | Trending problem in mobile category |

## What Was Generated

The pipeline classified this problem as **`json_formatter`** and generated the
following files:

| File | Lines | Role |
|------|-------|------|
| `README.md` | 19 | Usage documentation |
| `format_json.py` | 64 | Solution source |
| `requirements.txt` | 1 | Python dependencies |

## Running It

```bash
python format_json.py
```

Run a script with no arguments to see its usage instructions.

## How This Was Produced

1. **Scrape** - problems and trending posts were collected from Stack Overflow,
   Ask HN, GitHub issues, Hacker News, Reddit and Google Trends.
2. **Extract** - posts containing problem indicators were scored by engagement
   and source weight.
3. **Deduplicate** - the problem was compared against `data/solved_problems.json`
   by title similarity and keyword overlap.
4. **Generate** - keywords in the problem were matched to the `json_formatter`
   solution template, which produced the files listed above.

The generated code comes from a curated template selected by keyword matching,
not from a language model, so it addresses the problem's *category* rather than
its specific details. Review it before relying on it.
