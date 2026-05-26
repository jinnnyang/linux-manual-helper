---
title: "ppdhtml(1): cups html summary generator - Linux man page"
source: "https://linux.die.net/man/1/ppdhtml"
---

# ppdhtml(1) - Linux man page

## Name

ppdhtml - cups html summary generator

## Synopsis

**ppdhtml** [ -D *name[=value]* ] [ -I *include-directory* ] *source-file*

## Description

*ppdhtml* reads a driver information file and produces a HTML summary page that lists all of the drivers in a file and the supported options.

The *-D* option sets the named variable for use in the source file. It is equivalent to using the #define directive in the source file.

The *-I* option specifies an alternate include directory; multiple *-I* options can be supplied to add additional directories.

## See Also

***[ppdc](https://linux.die.net/man/1/ppdc)** (1)* , ***[ppdcfile](https://linux.die.net/man/5/ppdcfile)** (5)* , ***[ppdi](https://linux.die.net/man/1/ppdi)** (1)* , ***[ppdmerge](https://linux.die.net/man/1/ppdmerge)** (1)* , ***[ppdpo](https://linux.die.net/man/1/ppdpo)** (1)*  
http://localhost:631/help

## Copyright

Copyright 2007-2009 by Apple Inc.

## Referenced By

**[drv](https://linux.die.net/man/7/drv)** (7)