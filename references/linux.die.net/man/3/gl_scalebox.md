---
title: "gl_scalebox(3): scale pixmap - Linux man page"
source: "https://linux.die.net/man/3/gl_scalebox"
---

# gl_scalebox(3) - Linux man page

## Name

gl_scalebox - scale a pixmap

## Synopsis

**#include <vgagl.h>**

**void gl_scalebox(int** *w1* **, int** *h1* **, void *** *sdp* **, int** *w2* **, int** *h2* **, void *** *ddp* **);**

## Description

Scale the bitmap of size ( *w1* , *h1* ) at *sdp* to size ( *w2* , *h2* ) and store it at *ddp* , which must be a large enough buffer.

The pixel size of the current graphics context is used.

## See Also

***[svgalib](https://linux.die.net/man/7/svgalib)** (7)* , ***[vgagl](https://linux.die.net/man/7/vgagl)** (7)* , ***svgalib.conf** (5)* , ***[threedkit](https://linux.die.net/man/7/threedkit)** (7)* , ***testgl** (1)* , ***[gl_copybox](https://linux.die.net/man/3/gl_copybox)** (3)* , ***[gl_copyboxfromcontext](https://linux.die.net/man/3/gl_copyboxfromcontext)** (3)* , ***[gl_copyboxtocontext](https://linux.die.net/man/3/gl_copyboxtocontext)** (3)* , ***[gl_getbox](https://linux.die.net/man/3/gl_getbox)** (3)* , ***[gl_putbox](https://linux.die.net/man/3/gl_putbox)** (3)* .

## Author

This manual page was edited by Michael Weller <[eowmob@exp-math.uni-essen.de](mailto:eowmob@exp-math.uni-essen.de)>. The exact source of the referenced demo as well as of the original documentation is unknown.

It is very likely that both are at least to some extent are due to Harm Hanemaayer <[H.Hanemaayer@inter.nl.net](mailto:H.Hanemaayer@inter.nl.net)>.

Occasionally this might be wrong. I hereby asked to be excused by the original author and will happily accept any additions or corrections to this first version of the svgalib manual.

## Referenced By

**[gl_fillbox](https://linux.die.net/man/3/gl_fillbox)** (3), **[gl_putboxmask](https://linux.die.net/man/3/gl_putboxmask)** (3), **[gl_putboxmaskcompiled](https://linux.die.net/man/3/gl_putboxmaskcompiled)** (3), **[gl_putboxpart](https://linux.die.net/man/3/gl_putboxpart)** (3)