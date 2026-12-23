# Problem: How to improve `shutil.rmtree` performance on PolarDB-Filesystem over FUSE?

**Date:** 2026-12-24

**Source:** Stack Overflow

**Category:** productivity

**Why Selected:** Trending problem in productivity category

## Description

I'm using Python's shutil.rmtree to delete a directory with ~5000 files and 2000 subdirectories. On native ext4, it takes about 0.2 seconds. But when running on PolarDB-Filesystem — which is mounted via FUSE — the same operation takes over 3 seconds, even though the underlying storage is local SSD. Profiling shows that time is dominated by: cProfile snippet 5000 1.918 0.000 1.918 0.000 {built-in method posix.unlink} 2003 0.540 0.000 0.540 0.000 {built-in method posix.rmdir} This suggests the iss

## Original URL

https://stackoverflow.com/questions/79879799/how-to-improve-shutil-rmtree-performance-on-polardb-filesystem-over-fuse
