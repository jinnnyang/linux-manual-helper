---
title: lynx_parse(1) - Linux man page
source: "https://linux.die.net/man/1/lynx_parse"
---

# lynx_parse(1) - Linux man page

## Name

lynx_parse - a simple utility to convert Lynx bookmarks to XBEL

## Synopsis

**lynx_parse** *DIRECTORY* [ *OUTFILE* ]

## Description

The XML Bookmark Exchange Language, or XBEL, is an Internet "bookmarks" interchange format. **lynx_parse** parses Lynx bookmark files.

## Usage

**msie_parse** takes a Lynx *DIRECTORY* as input and prints the XBEL representation to stdout, unless *OUTFILE* was specified.

## Requires

Python

## See Also

*****[adr_parse](https://linux.die.net/man/1/adr_parse)** (1)*** **, ***[msie_parse](https://linux.die.net/man/1/msie_parse)** (1)* , ***[lynx](https://linux.die.net/man/1/lynx)** (1)* , ***[ns_parse](https://linux.die.net/man/1/ns_parse)** (1)* , ***[xbel_parse](https://linux.die.net/man/1/xbel_parse)** (1)* , ***[xbel2html](https://linux.die.net/man/1/xbel2html)** (1)***

[http://pyxml.sourceforge.net/topics/xbel/](http://pyxml.sourceforge.net/topics/xbel/)

## Author

Python XML Special Interest Group (XML-SIG)

This man-page was written by Jan Schaumann <[jschauma@netmeister.org](mailto:jschauma@netmeister.org)> as part of "The Missing Man Pages Project". Please see [http://www.netmeister.org/misc/m2p2/index.html](http://www.netmeister.org/misc/m2p2/index.html) for details.