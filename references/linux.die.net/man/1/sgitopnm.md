---
title: "sgitopnm(1): convert SGI image file to PNM - Linux man page"
source: "https://linux.die.net/man/1/sgitopnm"
---

# sgitopnm(1) - Linux man page

## Name

sgitopnm - convert a SGI image file to PNM

## Synopsis

**sgitopnm**

[ **-verbose** ]

[ **-channel** *c* ]

[ *SGIfile* ]

## Description

This program is part of **Netpbm** (1).

**sgitopnm** reads an SGI image file as input and produces a PGM image for a 2-dimensional (1 channel) input file, and a PPM image for a 3-dimensional (3 or more channels) input file.

Alternatively, the program produces a PGM image of any one of the channels in the input file.

## Options

**-verbose**

: Give some information about the SGI image file.

**-channel** *c*
: Extract channel *c* of the image as a PGM image. Without this option, **sgitopnm** extracts the first 3 channels as a PPM image or, if the input has only 1 channel, extracts that as a PGM image, and if the input has 2 channels, fails.

## References

SGI Image File Format documentation (draft v0.95) by Paul Haeberli ( *[paul@sgi.com](mailto:paul@sgi.com)* ). Available via ftp at sgi.com:graphics/SGIIMAGESPEC.

## See Also

**pnm** (1), **[pnmtosgi](https://linux.die.net/man/1/pnmtosgi)** (1)

## Author

Copyright © 1994 by Ingo Wilken ( *[Ingo.Wilken@informatik.uni-oldenburg.de](mailto:Ingo.Wilken@informatik.uni-oldenburg.de)* )