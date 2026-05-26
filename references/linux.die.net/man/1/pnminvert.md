---
title: "pnminvert(1): invert PNM image - Linux man page"
source: "https://linux.die.net/man/1/pnminvert"
---

# pnminvert(1) - Linux man page

## Name

pnminvert - invert a PNM image

## Synopsis

**pnminvert**

[ *pnmfile* ]

## Description

This program is part of **Netpbm** (1).

**pnminvert** reads a PNM image as input, inverts it black for white, and produces a PNM image as output.

If the image is grayscale, **pnminvert** replaces a pixel with one of complementary brightness, i.e. if the original pixel has gamma-adjusted gray value G, the output pixel has gray value maxval - G.

If the image is color, **pnminvert** inverts each individual RGB component the same as for a grayscale image.

## See Also

**pnm** (1)

## Author

Copyright © 1989 by Jef Poskanzer.

## Referenced By

**[pamarith](https://linux.die.net/man/1/pamarith)** (1), **[pamfunc](https://linux.die.net/man/1/pamfunc)** (1), **[pbmmask](https://linux.die.net/man/1/pbmmask)** (1), **[pnmpaste](https://linux.die.net/man/1/pnmpaste)** (1)