---
title: pbmtocis(1) - Linux man page
source: "https://linux.die.net/man/1/pbmtocis"
---

# pbmtocis(1) - Linux man page

## Name

pbmtocis - convert a PBM image to a CompuServe RLE image

## Synopsis

**pbmtocis** [ **-i** ] [ **-w** ] [ *cisfile* ]

## Description

This program is part of **Netpbm** (1).

**pbmtocis** reads a PBM image as input and produces a CompuServe RLE image as output.

## Options

**-i**

Inverse: Reverse the mapping of foreground/background to black/white.

**-w**

If the input image is smaller than the fixed size of the output image, pad with white pixels rather than black.

## See Also

**[cistopbm](https://linux.die.net/man/1/cistopbm)** (1), **pbm** (1) CompuServe RLE file format

## History

**pbmtocis** was new in Netpbm 10.48 (September 2009).

## Author

Copyright © 2009 John Elliot <[jce@seasip.demon.co.uk](mailto:jce@seasip.demon.co.uk)>