# Problem: jQuery $.getJSON method still giving CORS error

**Date:** 2026-12-06

**Source:** Stack Overflow

**Category:** webdev

**Why Selected:** Trending problem in webdev category

## Description

Here's my code based off this question $(document).ready(function(){ $('#new-quote').click(function(){ var url = 'http://api.forismatic.com/api/1.0/?format=jsonp&jsonp=_'; $.getJSON(url, function(data){ console.log(data); }); }); }); This get's me the error: XMLHttpRequest cannot load http://api.forismatic.com/api/1.0/?format=jsonp&jsonp= . Redirect from ' http://api.forismatic.com/api/1.0/?format=jsonp&jsonp= ' to ' http://forismatic.com/ ' has been blocked by CORS policy: No 'Access-Control-Al

## Original URL

https://stackoverflow.com/questions/41242502/jquery-getjson-method-still-giving-cors-error
