---
title: xbel_parse(1) - Linux man page
source: "https://linux.die.net/man/1/xbel_parse"
---

# xbel_parse(1) - Linux man page

## Name

xbel_parse - a simple utility to convert XBEL files to a bookmark file

## Synopsis

**xbel_parse** *OPTION*

## Description

The XML Bookmark Exchange Language, or XBEL, is an Internet "bookmarks" interchange format. **xbel_parse** parses XBEL files and generates a valid bookmark file for the specified browser.

## Usage

**xbel_parse** only reads from stdin. In addition, one of the following options must be specified. The output is printed to stdout.

## Options

You must specify one of the following options:

**--opera**
: Generate a bookmark file for Opera

**--netscape**
: Generate a bookmark file for Netscape

**--msie**
: Generate a bookmark file for Internet Explorer

**--lynx** [ *directory* ]
: Generate a bookmark file for Lynx, and optionally write the file to the specified *directory*

**--xbel**
: Generate XBEL file

## Example

$> ns_parse nsbookmarks xbel.file  
$> cat xbel.file | xbel_parse --netscape > nsbookmarks.2

## Requires

Python

## See Also

*****[adr_parse](https://linux.die.net/man/1/adr_parse)** (1)*** **, ***[msie_parse](https://linux.die.net/man/1/msie_parse)** (1)* , ***[lynx](https://linux.die.net/man/1/lynx)** (1)* , ***[lynx_parse](https://linux.die.net/man/1/lynx_parse)** (1)* , ***[ns_parse](https://linux.die.net/man/1/ns_parse)** (1)* , ***xbel_parse** (1)* , ***[xbel2html](https://linux.die.net/man/1/xbel2html)** (1)***

[http://pyxml.sourceforge.net/topics/xbel/](http://pyxml.sourceforge.net/topics/xbel/)

## Author

Python XML Special Interest Group (XML-SIG)

This man-page was written by Jan Schaumann <[jschauma@netmeister.org](mailto:jschauma@netmeister.org)> as part of "The Missing Man Pages Project". Please see [http://www.netmeister.org/misc/m2p2/index.html](http://www.netmeister.org/misc/m2p2/index.html) for details.