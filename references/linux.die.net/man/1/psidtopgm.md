---
title: psidtopgm(1) - Linux man page
source: "https://linux.die.net/man/1/psidtopgm"
---

# psidtopgm(1) - Linux man page

## Name

psidtopgm - convert PostScript 'image' data to a PGM image

## Synopsis

**psidtopgm** *width height bits/sample* [ *imagedata* ]

## Description

This program is part of **Netpbm** (1).

**psidtopgm** reads the 'image' data from a PostScript file as input and produces a PGM image as output.

This program is obsoleted by **pstopnm** .

What follows was written before **pstopnm** existed.

This is a very simple and limited program, and is here only because so many people have asked for it. To use it you have to *manually* extract the readhexstring data portion from your PostScript file, and then give the width, height, and bits/sample on the command line. Before you attempt this, you should *at least* read the description of the 'image' operator in the PostScript Language Reference Manual.

It would probably not be too hard to write a script that uses this filter to read a specific variety of PostScript image, but the variation is too great to make a general-purpose reader. Unless, of course, you want to write a full-fledged PostScript interpreter...

## See Also

**[pnmtops](https://linux.die.net/man/1/pnmtops)** (1), **pgm** (1)

## Author

Copyright © 1989 by Jef Poskanzer.

## Referenced By

**[pbmtoepsi](https://linux.die.net/man/1/pbmtoepsi)** (1), **[pbmtolps](https://linux.die.net/man/1/pbmtolps)** (1), **[pstopnm](https://linux.die.net/man/1/pstopnm)** (1)