---
title: whatis(1) - Linux man page
source: "https://linux.die.net/man/1/whatis"
---

# whatis(1) - Linux man page

## Name

whatis - search the whatis database for complete words.

## Synopsis

**whatis** keyword ...

## Description

whatis searches a set of database files containing short descriptions of system commands for keywords and displays the result on the standard output. Only complete word matches are displayed.

The whatis database is created using the command /usr/sbin/makewhatis.

## Author

John W. Eaton was the original author of **man** . Zeyd M. Ben-Halim released man 1.2, and Andries Brouwer followed up with versions 1.3 thru 1.5p. Federico Lucifredi <[flucifredi@acm.org](mailto:flucifredi@acm.org)> is the current maintainer.

## See Also

**[apropos](https://linux.die.net/man/1/apropos)** (1), **[man](https://linux.die.net/man/1/man)** (1).

## Referenced By

**[makewhatis](https://linux.die.net/man/8/makewhatis)** (8), **[man](https://linux.die.net/man/7/man)** (7), **[urn](https://linux.die.net/man/7/urn)** (7), **[wtfindex](https://linux.die.net/man/6/wtfindex)** (6)