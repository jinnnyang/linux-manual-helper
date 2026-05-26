---
title: pbmtogo(1) - Linux man page
source: "https://linux.die.net/man/1/pbmtogo"
---

# pbmtogo(1) - Linux man page

## Name

pbmtogo - convert a PBM image into compressed GraphOn graphics

## Synopsis

**pbmtogo** [ *pbmfile* ]

## Description

This program is part of **Netpbm** (1).

**pbmtogo** reads a PBM image as input and produces 2D compressed GraphOn graphics as output.

Be sure to set up your GraphOn with the following modes: 8 bits / no parity; obeys no XON/XOFF; NULs are accepted. These are all on the Comm menu. Also, remember to turn off tty post processing. Note that there is no gotopbm tool.

## See Also

**pbm** (1)

## Author

Copyright © 1988, 1989 by Jef Poskanzer, Michael Haberler, and Bo Thide'.