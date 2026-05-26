---
title: "ppdi(1): import ppd files - Linux man page"
source: "https://linux.die.net/man/1/ppdi"
---

# ppdi(1) - Linux man page

## Name

ppdi - import ppd files

## Synopsis

**ppdi** [ -I *include-directory* ] [ -o *source-file* ] *ppd-file* [ *ppd-file2* ... ppd-fileN ]

## Description

*ppdi* imports one or more PPD files into a PPD compiler source file. Multiple languages of the same PPD file are merged into a single printer definition to facilitate accurate changes for all localizations.

The *-o* option specifies the PPD source file to update. If the source file does not exist, a new source file is created. Otherwise the existing file is merged with the new PPD **file** (s) on the command-line. If no source file is specified, the filename "ppdi.drv" is used.

## See Also

***[ppdc](https://linux.die.net/man/1/ppdc)** (1)* , ***[ppdhtml](https://linux.die.net/man/1/ppdhtml)** (1)* , ***[ppdmerge](https://linux.die.net/man/1/ppdmerge)** (1)* , ***[ppdpo](https://linux.die.net/man/1/ppdpo)** (1)* , ***[ppdcfile](https://linux.die.net/man/5/ppdcfile)** (5)*  
http://localhost:631/help

## Copyright

Copyright 2007-2009 by Apple Inc.

## Referenced By

**[drv](https://linux.die.net/man/7/drv)** (7)