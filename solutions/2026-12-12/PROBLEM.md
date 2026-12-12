# Problem: Bug: after upgrading from 0.3.0, my graph is invisible inside any project and migrate cannot find it

**Date:** 2026-12-12

**Source:** GitHub Issues

**Category:** general

**Why Selected:** Trending problem in general category

## Description

### What happens On 0.3.0 every project used one graph at `~/.selfgraph/default.kuzu`. After upgrading to main, I ran the CLI inside a project folder (a git repo under my home). SelfGraph does not see that file at all: - the default open tries to start a fresh HydraDB node for the project instead of raising `store_migration_required`, and it writes `migrated` into the new node folder even though the start failed; - `selfgraph migrate` says there is no graph, because it only looks for `~/.selfgra

## Original URL

https://github.com/hydra-db/selfgraph/issues/1208
