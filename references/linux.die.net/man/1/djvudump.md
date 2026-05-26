---
title: "djvudump(1): internal structure of DjVu files - Linux man page"
source: "https://linux.die.net/man/1/djvudump"
---

# djvudump(1) - Linux man page

## Name

djvudump - Display internal structure of DjVu files.

## Synopsis

**djvudump** *djvufiles* **...**

## Description

Program **djvudump** prints an indented representation of the chunk structure of any DjVu files. Each line represent contains a chunk ID followed by the chunk size. Lines are indented in order to reflect the hierarchical structure of the IFF files. The page identifier is printed between curly braces when a bundled multi-page DjVu document is recognized. Additional information about each chunk is provided when **djvudump** recognizes the chunk name and knows how to summarize the chunk data.

## Remarks

This program is in fact able to describe any file complying with the Electronic Arts IFF 85 specification. This includes a number of graphical and sound file formats.

## Credits

This program was written by L'eon Bottou <[leonb@users.sourceforge.net](mailto:leonb@users.sourceforge.net)> and was then improved by Andrei Erofeev <[andrew_erofeev@yahoo.com](mailto:andrew_erofeev@yahoo.com)>, Bill Riemers <[docbill@sourceforge.net](mailto:docbill@sourceforge.net)> and many others.

## See Also

***[djvu](https://linux.die.net/man/1/djvu)** (1)*

## Referenced By

**[djvused](https://linux.die.net/man/1/djvused)** (1)