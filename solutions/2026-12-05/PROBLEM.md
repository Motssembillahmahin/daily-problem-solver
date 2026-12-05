# Problem: Java File can't open certain files

**Date:** 2026-12-05

**Source:** Stack Overflow

**Category:** general

**Why Selected:** Trending problem in general category

## Description

I'm trying to open files from within Java with something like this: java.awt.Desktop.getDesktop().open(new File("c:\\coolfile.txt"); Of course, it all works fine and dandy in most cases. HOWEVER! When I have a file with the unicode character u3000 , I cannot open it! Even if the file exists. For example: java.awt.Desktop.getDesktop().open(new File("c:\\coolfile\u3000withweirdname.txt"); I get an Exception, EVEN WHEN THE FILE EXISTS [java] java.io.IOException: Failed to open file:/E:/_prog/test%E

## Original URL

https://stackoverflow.com/questions/9628976/java-file-cant-open-certain-files
