# Problem: Link the source issue in public factory Slack run posts

**Date:** 2026-12-17

**Source:** GitHub Issues

**Category:** general

**Why Selected:** Trending problem in general category

## Description

## Problem On `main`, a newly admitted factory run's public Slack thread root renders `Factory run `. Its progress card also renders the UUID. Someone following the channel cannot open the source issue from the run announcement. This regresses the private factory Slack root/card behavior, which carries the issue URL. The current public progress test asserts the UUID in the root, so it does not catch the regression. Relevant production paths: `apps/worker/src/curie_worker/factory_slack_progress.p

## Original URL

https://github.com/curie-eng/curie/issues/6341
