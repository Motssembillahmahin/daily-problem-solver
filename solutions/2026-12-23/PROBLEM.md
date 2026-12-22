# Problem: Java File with filename in UTF-8

**Date:** 2026-12-23

**Source:** Stack Overflow

**Category:** devops

**Why Selected:** Trending problem in devops category

## Description

I'm writing a web application running on Tomcat. Within this web application I want to create/save files like this: File destFile = new File(path + "/" + fileName); destFile.createNewFile(); Now the tricky thing is that the fileName is a UTF-8 encoded string. Unfortunately all UTF-8 characters such as German umlauts get replaced by "?" in the name of the file which is actually created. So a fileName "hellö.txt" ends as "hell?.txt". How can I fix this? I'm running on a Ubuntu 14.04 server and as 

## Original URL

https://stackoverflow.com/questions/43330734/java-file-with-filename-in-utf-8
