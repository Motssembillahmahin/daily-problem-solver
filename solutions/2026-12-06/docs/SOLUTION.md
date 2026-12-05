# Solution Notes

Generated on 2026-12-06 by the Daily Problem Solver pipeline.

## Problem

**jQuery $.getJSON method still giving CORS error**

Here's my code based off this question $(document).ready(function(){ $('#new-quote').click(function(){ var url = 'http://api.forismatic.com/api/1.0/?format=jsonp&jsonp=_'; $.getJSON(url, function(data){ console.log(data); }); }); }); This get's me the error: XMLHttpRequest cannot load http://api.forismatic.com/api/1.0/?format=jsonp&jsonp= . Redirect from ' http://api.forismatic.com/api/1.0/?format=jsonp&jsonp= ' to ' http://forismatic.com/ ' has been blocked by CORS policy: No 'Access-Control-Al

| | |
|---|---|
| Source | Stack Overflow |
| Category | webdev |
| Original URL | https://stackoverflow.com/questions/41242502/jquery-getjson-method-still-giving-cors-error |
| Selected because | Trending problem in webdev category |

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
