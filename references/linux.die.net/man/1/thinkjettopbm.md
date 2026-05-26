---
title: thinkjettopbm(1) - Linux man page
source: "https://linux.die.net/man/1/thinkjettopbm"
---

# thinkjettopbm(1) - Linux man page

## Name

thinkjettopbm - convert HP ThinkJet printer commands file to PBM

## Synopsis

**thinkjettopbm**

[ **-d** ]

[ *thinkjet_file* ]

## Description

This program is part of **Netpbm** (1).

**thinkjettopbm** reads HP ThinkJet printer commands from the standard input, or *thinkjet_file* if specified, and writes a PBM image to Standard Output.

**thinkjettopbm** silently ignores text and non-graphics command sequences.

The **-d** option turns on debugging messages which are written to the standard error stream.

## Limitations

The program handles only a small subset of ThinkJet command sequences, but enough to convert screen images from older HP test equipment.

## See Also

**pnmtopclx.html** (1), **pbmtolj.html** (1), **[ppmtopj](https://linux.die.net/man/1/ppmtopj)** (1), **[ppmtopj](https://linux.die.net/man/1/ppmtopj)** (1), **thinkjettopbm** (1), **pbm** (1), **[pjtoppm](https://linux.die.net/man/1/pjtoppm)** (1)

## Author

Copyright © 2001 by W. Eric Norum

## Referenced By

**[pbmtolj](https://linux.die.net/man/1/pbmtolj)** (1), **[pnmtopclxl](https://linux.die.net/man/1/pnmtopclxl)** (1), **[ppmtolj](https://linux.die.net/man/1/ppmtolj)** (1)