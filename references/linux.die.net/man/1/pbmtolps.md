---
title: "pbmtolps(1): convert PBM image to PostScript - Linux man page"
source: "https://linux.die.net/man/1/pbmtolps"
---

# pbmtolps(1) - Linux man page

## Name

pbmtolps - convert PBM image to PostScript

## Synopsis

**pbmtolps** [ **-dpi** *n* ] [ *pbmfile* ]

## Description

This program is part of **Netpbm** (1).

**pbmtolps** reads a PBM image as input and outputs PostScript. The output Postscript uses lines instead of the image operator to generate a (device dependent) picture which will be imaged much faster.

The Postscript path length is constrained to be less that 1000 points so that no limits are overrun on the Apple Laserwriter and (presumably) no other printers.

## See Also

**[pnmtops](https://linux.die.net/man/1/pnmtops)** (1), **[pstopnm](https://linux.die.net/man/1/pstopnm)** (1), **[pbmtoepsi](https://linux.die.net/man/1/pbmtoepsi)** (1), **[psidtopgm](https://linux.die.net/man/1/psidtopgm)** (1), **gs** , **pbm** (1),

## Author

George Phillips < *[phillips@cs.ubc.ca](mailto:phillips@cs.ubc.ca)* >

## Referenced By

**[pbmtopsg3](https://linux.die.net/man/1/pbmtopsg3)** (1)