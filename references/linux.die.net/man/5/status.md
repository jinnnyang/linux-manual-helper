---
title: "status(5): server status database - Linux man page"
source: "https://linux.die.net/man/5/status"
---

# status(5) - Linux man page

## Name

status - server status database

## Description

Files in the **status** directory in the *Hyla FAX* spooling area contain status information about each running server. Files are named according to the modem being serviced. Files without a suffix contain a single line of ASCII text that indicates what the server is currently doing: ''Running and idle'', ''Sending to ...'', ''Answering the phone'', etc. The contents of the file **any.info** is returned by the **[faxstat](https://linux.die.net/man/1/faxstat)** (1) program when given the **-i** option; it should contain information about the server system including an administrative contact, its location, usage conventions, etc.

## See Also

**faxq** (8C), **faxsend** (8C), **pagesend** (8C), **faxgetty** (8C), **hfaxd** (8C), **[faxstat](https://linux.die.net/man/1/faxstat)** (1)