# Problem: [3.1] Follow-ups to reading files before the reply: restarts, storage down, voice notes counted twice

**Date:** 2026-12-25

**Source:** GitHub Issues

**Category:** automation

**Why Selected:** Trending problem in automation category

## Description

## Why The second review of #486 (files read and saved before the reply) found the main fix sound and safe to release, with four follow-ups. Each was reproduced with a test: https://github.com/yangelides17/zoh-mvp-v3/pull/486 ## Serves #482 (one file pipeline, tracker 3.1): each file is read fully, understood once and found once. ## What's wrong and what should happen 1. **A file already read can be marked failed.** A text picked up after a restart downloads its file again. If that download fail

## Original URL

https://github.com/yangelides17/zoh-mvp-v3/issues/506
