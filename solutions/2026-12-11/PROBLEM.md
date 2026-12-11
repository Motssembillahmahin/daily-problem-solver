# Problem: unknown encoding: idna in socket.py

**Date:** 2026-12-11

**Source:** Stack Overflow

**Category:** general

**Why Selected:** Trending problem in general category

## Description

Got a strange problem in socket.py stemming from the line: httpd = simple_server.make_server("", port, WSGI.Controller) However this only happens in runtime mode, it runs ok in debug mode! File "C:\Program Files\Python315\Lib\socket.py", line 826, in getfqdn hostname, aliases, ipaddrs = gethostbyaddr(name) ~~~~~~~~~~~~~^^^^^^ LookupError: unknown encoding: idna Main.py : from wsgiref import simple_server import Import1 def dummy(): pass httpd = simple_server.make_server("", 8000, dummy) Import1.

## Original URL

https://stackoverflow.com/questions/80019322/unknown-encoding-idna-in-socket-py
