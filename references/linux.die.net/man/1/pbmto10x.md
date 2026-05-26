---
title: pbmto10x(1) - Linux man page
source: "https://linux.die.net/man/1/pbmto10x"
---

# pbmto10x(1) - Linux man page

## Name

pbmto10x - convert a PBM image into Gemini 10X printer graphics

## Synopsis

**pbmto10x** [ **-h** ] [ *pbmfile* ]

## Description

This program is part of **Netpbm** (1).

**pbmto10x** reads a PBM image as input and produces a file of Gemini 10X printer graphics as output. The 10x's printer codes are alleged to be similar to the Epson codes.

Note that there is no 10xtopbm tool - this transformation is one way.

## Options

The resolution is normally 60H by 72V. If you specify the **-h** option, resolution is 120H by 144V. You may find it useful to rotate landscape images before printing.

## See Also

**pbm** (1)

## Author

Copyright © 1990 by Ken Yap