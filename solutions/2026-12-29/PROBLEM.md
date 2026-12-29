# Problem: fix(windows): replacing a session's sign-in file or the stored grant can fail while another handle reads it

**Date:** 2026-12-29

**Source:** GitHub Issues

**Category:** ai_ml

**Why Selected:** Trending problem in ai_ml category

## Description

On Windows a file that another handle has open cannot be replaced by rename, and one that is being replaced cannot be opened. That was measured on a hosted runner in #1008: "used by another process" on the read, "Access is denied" on the rename. #1008 fixed it for the stored model list only. Two other files on the runtime that Windows supports are written the same way and are read with no lock held. This was read in the code at `ad663b4c9`; it has not been reproduced. - **A 1.x session's sign-in

## Original URL

https://github.com/futurelastic/muster/issues/1009
