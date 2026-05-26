---
title: "pbmtoxbm(1): convert PBM image to X11 bitmap - Linux man page"
source: "https://linux.die.net/man/1/pbmtoxbm"
---

# pbmtoxbm(1) - Linux man page

## Name

pbmtoxbm - convert a PBM image to an X11 bitmap

## Synopsis

**pbmtoxbm**

[{ **-x10** | **-x11** }]

[ *pbmfile* ]

## Description

This program is part of **Netpbm** (1).

**pbmtoxbm** reads a PBM image as input and produces an X10 or X11 bitmap as output.

## Options

**-x10**

This option causes **pbmtoxbm** to generate the X10 version of XBM.
You may not specify this with **-x11** .

This option was new with Netpbm 10.37 (December 2006). Before that, use **pbmtox10bm** instead.
**-x11**

This option causes **pbmtoxbm** to generate the X11 version of XBM.
You may not specify this with **-x10** .

The X11 version is the default, so this option has no effect.

This option was new with Netpbm 10.37 (December 2006).

## See Also

**[pbmtox10bm](https://linux.die.net/man/1/pbmtox10bm)** (1), **[xbmtopbm](https://linux.die.net/man/1/xbmtopbm)** (1), **pbm** (1)

## Author

Copyright © 1988 by Jef Poskanzer.