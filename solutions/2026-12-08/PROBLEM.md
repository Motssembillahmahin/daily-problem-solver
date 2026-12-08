# Problem: Trying to df.pivot() after pd.concat() to make a table but I got "ValueError: Index contains duplicate entries, cannot reshape"

**Date:** 2026-12-08

**Source:** Stack Overflow

**Category:** productivity

**Why Selected:** Trending problem in productivity category

## Description

I want to turn a DataFrame into a table for easier comprehension for my meat brain, but my code is not working. As Test, I used a test file like this (Table of Test.txt): Type Alpha Type Beta Type Gamma A 100 A 110 A 100 B 50 B 40 B 60 C 1 C 1 C 0 X 1 Y 2 Z 1 And I wanted to turn it into this: Type Alpha Beta Gamma A 100 110 100 B 50 40 60 C 1 1 0 X 1 Nan Nan Y Nan 2 Nan Z Nan Nan 1 (I would turn Nans into 0s later.) I did get help to make a code for it but when it came time to pivot it, I ran i

## Original URL

https://stackoverflow.com/questions/80019986/trying-to-df-pivot-after-pd-concat-to-make-a-table-but-i-got-valueerror-in
