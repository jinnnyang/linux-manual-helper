---
title: "pgmenhance(1): edge-enhance PGM image - Linux man page"
source: "https://linux.die.net/man/1/pgmenhance"
---

# pgmenhance(1) - Linux man page

## Name

pgmenhance - edge-enhance a PGM image

## Synopsis

**pgmenhance**

[- *N* ]

[ *pgmfile* ]

## Description

This program is part of **Netpbm** (1).

**pgmenhance** reads a PGM image as input, enhances the edges, and writes a PGM image as output.

The edge enhancing technique is taken from Philip R. Thompson's 'xim' program, which in turn took it from section 6 of 'Digital Halftones by Dot Diffusion', D. E. Knuth, ACM Transaction on Graphics Vol. 6, No. 4, October 1987, which in turn got it from two 1976 papers by J. F. Jarvis et. al.

## Options

The optional **-** *N* option should be a digit from 1 to 9. 1 is the lowest level of enhancement; 9 is the highest. The default is 9.

## See Also

**[pgmedge](https://linux.die.net/man/1/pgmedge)** (1), **pgm** (1)

## Author

Copyright © 1989 by Jef Poskanzer.

## Referenced By

**[pamedge](https://linux.die.net/man/1/pamedge)** (1), **[pnmnlfilt](https://linux.die.net/man/1/pnmnlfilt)** (1)