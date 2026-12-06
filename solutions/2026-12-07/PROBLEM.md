# Problem: Reset or re-read stdin in Python?

**Date:** 2026-12-07

**Source:** Stack Overflow

**Category:** general

**Why Selected:** Trending problem in general category

## Description

I have some parsing scripts which accept input from either a file or stdin and parse them using pandas read_csv , which takes a file-like object as its input. Sometimes the header differs, so I had it set up with try-except to try reading in the file, but if it fails to parse, then try with an alternative header specification. This works for files, but if I use stdin as the input, it seems that the header line gets "consumed" by the first attempt at read_csv . I am wondering if there is a way to

## Original URL

https://stackoverflow.com/questions/36488278/reset-or-re-read-stdin-in-python
