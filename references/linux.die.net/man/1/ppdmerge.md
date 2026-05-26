---
title: "ppdmerge(1): merge ppd files - Linux man page"
source: "https://linux.die.net/man/1/ppdmerge"
---

# ppdmerge(1) - Linux man page

## Name

ppdmerge - merge ppd files

## Synopsis

**ppdmerge** [ -o *output-ppd-file* ] *ppd-file ppd-file2* [ *...* ppd-fileN ]

## Description

*ppdmerge* merges two or more PPD files into a single, multi-language PPD file.

The *-o* option specifies the PPD file to create. If not specified, the merged PPD file is written to the standard output. If the output file already exists, the new

## Notes

*ppdmerge* does not check whether the merged PPD files are for the same device. Merging of different device PPDs will yield unpredictable results.

## See Also

***cupsprofile** (1)* , ***[ppdc](https://linux.die.net/man/1/ppdc)** (1)* , ***[ppdhtml](https://linux.die.net/man/1/ppdhtml)** (1)* , ***[ppdi](https://linux.die.net/man/1/ppdi)** (1)* , ***[ppdpo](https://linux.die.net/man/1/ppdpo)** (1)* , ***[ppdcfile](https://linux.die.net/man/5/ppdcfile)** (5)*  
http://localhost:631/help

## Copyright

Copyright 2007-2009 by Apple Inc.

## Referenced By

**[drv](https://linux.die.net/man/7/drv)** (7)