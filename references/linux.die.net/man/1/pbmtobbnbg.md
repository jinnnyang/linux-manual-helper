---
title: pbmtobbnbg(1) - Linux man page
source: "https://linux.die.net/man/1/pbmtobbnbg"
---

# pbmtobbnbg(1) - Linux man page

## Name

pbmtobbnbg - convert a PBM image into BitGraph graphics

## Synopsis

**pbmtobbng** [ *rasterop* ] [ *x y* ]

## Description

This program is part of **Netpbm** (1).

**pbmtobbnbg** reads a portable bitmap as input and produces BBN BitGraph terminal Display Pixel Data (DPD) sequence as output.

The rasterop can be specified on the command line. If this is omitted, 3 (replace) will be used. A position in (x,y) coordinates can also be specified. If both are given, the rasterop comes first. The portable bitmap is always taken from the standard input.

Note that there is no bgtopbm tool.

## See Also

**pbm** (1)

## Author

Copyright 1989 by Mike Parker.