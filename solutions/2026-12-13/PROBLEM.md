# Problem: fix(recovery): session_cap_split intake and apply-split must reuse legacy unmarked splits instead of duplicating

**Date:** 2026-12-13

**Source:** GitHub Issues

**Category:** general

**Why Selected:** Trending problem in general category

## Description

## Problem Terminal-blocker intake offers `next_action: session_cap_split` for parents that were split before the helper wrote public markers. Such a split exists only as a brief-owner section ` -->` plus a native `blocked_by` edge, with no ` -->` marker. On that queue entry, following `reference/recovery-policy.md` literally (`recovery-policy-helper.sh apply-split`) files a duplicate split. `_rp_find_split` matches only the marker, so it misses the existing chain. Observed this pulse cycle: a m

## Original URL

https://github.com/marcusquinn/aidevops/issues/42846
