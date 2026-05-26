---
title: macptopbm(1) - Linux man page
source: "https://linux.die.net/man/1/macptopbm"
---

# macptopbm(1) - Linux man page

## Name

macptopbm - convert a MacPaint file into a PBM image

## Synopsis

**macptopbm** [ **-extraskip** *N* ] [ *macpfile* ]

## Description

This program is part of **Netpbm** (1).

**macptopbm** reads a MacPaint file as input and produces a PBM image as output.

## Options

You can abbreviate any option to its shortest unique prefix.

**-extraskip**
: This option is to get around a problem with some methods of transferring files from the Mac world to the Unix world. Most of these methods leave the Mac files alone, but a few of them add the 'finderinfo' data onto the front of the Unix file. This means an extra 128 bytes to skip over when reading the file. The symptom to watch for is that the resulting PBM file looks shifted to one side. If you get this, try **-extraskip** 128, and if that still doesn't look right try another value.

## See Also

**picttoppm** (1), **[pbmtomacp](https://linux.die.net/man/1/pbmtomacp)** (1), **pbm** (1)

## Author

Copyright © 1988 by Jef Poskanzer.

The MacPaint-reading code is copyright (c) 1987 by Patrick J. Naughton ( *[naughton@wind.sun.com](mailto:naughton@wind.sun.com)* ).