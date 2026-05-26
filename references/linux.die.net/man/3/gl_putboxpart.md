---
title: gl_putboxpart(3) - Linux man page
source: "https://linux.die.net/man/3/gl_putboxpart"
---

# gl_putboxpart(3) - Linux man page

## Name

gl_putboxpart - copy a partial pixmap to a rectangular area

## Synopsis

**#include <vgagl.h>**

**void gl_putboxpart(int** *x* **, int** *y* **, int** *w* **, int** *h* **, int** *bw* **, int** *bh* **, void *** *dp* **, int** *xo* **, int** *yo* **);**

## Description

Copy the contents of a memory buffer *dp* to a rectangular bitmap at position ( *x* , *y* ) with size ( *w* , *h* ).

However, only a part of size ( *bw* , *bh* ) starting at offset ( *xo* , *yo* ) in the pixmap is copied.

Pixmaps are in row-major order. The source pixmap memory has the size *w* * *h* * **BYTESPERPIXEL** .

## See Also

***[svgalib](https://linux.die.net/man/7/svgalib)** (7)* , ***[vgagl](https://linux.die.net/man/7/vgagl)** (7)* , ***svgalib.conf** (5)* , ***[threedkit](https://linux.die.net/man/7/threedkit)** (7)* , ***testgl** (1)* , ***[gl_compileboxmask](https://linux.die.net/man/3/gl_compileboxmask)** (3)* , ***[gl_compiledboxmasksize](https://linux.die.net/man/3/gl_compiledboxmasksize)** (3)* , ***[gl_copybox](https://linux.die.net/man/3/gl_copybox)** (3)* , ***[gl_copyboxfromcontext](https://linux.die.net/man/3/gl_copyboxfromcontext)** (3)* , ***[gl_copyboxtocontext](https://linux.die.net/man/3/gl_copyboxtocontext)** (3)* , ***[gl_fillbox](https://linux.die.net/man/3/gl_fillbox)** (3)* , ***[gl_getbox](https://linux.die.net/man/3/gl_getbox)** (3)* , ***[gl_putbox](https://linux.die.net/man/3/gl_putbox)** (3)* , ***[gl_putboxmask](https://linux.die.net/man/3/gl_putboxmask)** (3)* , ***[gl_putboxmaskcompiled](https://linux.die.net/man/3/gl_putboxmaskcompiled)** (3)* , ***[gl_scalebox](https://linux.die.net/man/3/gl_scalebox)** (3)* .

## Author

This manual page was edited by Michael Weller <[eowmob@exp-math.uni-essen.de](mailto:eowmob@exp-math.uni-essen.de)>. The exact source of the referenced demo as well as of the original documentation is unknown.

It is very likely that both are at least to some extent are due to Harm Hanemaayer <[H.Hanemaayer@inter.nl.net](mailto:H.Hanemaayer@inter.nl.net)>.

Occasionally this might be wrong. I hereby asked to be excused by the original author and will happily accept any additions or corrections to this first version of the svgalib manual.