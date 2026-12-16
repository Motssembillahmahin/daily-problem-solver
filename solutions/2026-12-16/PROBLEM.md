# Problem: How to convert mbox into csv format using python?

**Date:** 2026-12-16

**Source:** Stack Overflow

**Category:** data

**Why Selected:** Trending problem in data category

## Description

I am writing to convert email Mbox format into CSV using Python 3 import mailbox import csv writer = csv.writer(open(r"...\clean_mail.csv", "w")) for message in mailbox.mbox(r'...\Inbox-001.mbox'): if message.is_multipart(): content = ''.join(part.get_payload() for part in message.get_payload()) else: content = message.get_payload() writer.writerow([message['subject'],message['from'], message['date'], content]) This is the error I am getting. TypeError Traceback (most recent call last) <ipython-

## Original URL

https://stackoverflow.com/questions/65717822/how-to-convert-mbox-into-csv-format-using-python
