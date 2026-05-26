---
title: "ppdpo(1): ppd message catalog generator - Linux man page"
source: "https://linux.die.net/man/1/ppdpo"
---

# ppdpo(1) - Linux man page

## Name

ppdpo - ppd message catalog generator

## Synopsis

**ppdpo** [ -D *name[=value]* ] [ -I *include-directory* ] [ -o *output-file* ] *source-file*

## Description

*ppdpo* extracts UI strings from PPDC source files and updates either a GNU gettext or Mac OS X strings format message catalog source file for translation.

The *-D* option sets the named variable for use in the source file. It is equivalent to using the #define directive in the source file.

The *-I* option specifies an alternate include directory; multiple *-I* options can be supplied to add additional directories.

The *-o* option specifies the output file. The supported extensions are ".po" or ".po.gz" for GNU gettext format message catalogs and ".strings" for Mac OS X strings files.

## See Also

***[ppdc](https://linux.die.net/man/1/ppdc)** (1)* , ***[ppdhtml](https://linux.die.net/man/1/ppdhtml)** (1)* , ***[ppdi](https://linux.die.net/man/1/ppdi)** (1)* , ***[ppdmerge](https://linux.die.net/man/1/ppdmerge)** (1)* , ***[ppdcfile](https://linux.die.net/man/5/ppdcfile)** (5)*  
http://localhost:631/help

## Copyright

Copyright 2007-2009 by Apple Inc.

## Referenced By

**[drv](https://linux.die.net/man/7/drv)** (7)