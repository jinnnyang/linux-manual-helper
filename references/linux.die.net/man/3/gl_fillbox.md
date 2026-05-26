---
title: "gl_fillbox(3): fill rectangular area - Linux man page"
source: "https://linux.die.net/man/3/gl_fillbox"
---

# gl_fillbox(3) - Linux man page

## Name

gl_fillbox - fill a rectangular area

## Synopsis

**#include <vgagl.h>**

**void gl_fillbox(int** *x* **, int** *y* **, int** *w* **, int** *h* **, int** *c* **);**

## Description

Fill a rectangular area at position ( *x* , *y* ) with size ( *w* , *h* ) of the screen with a single color *c* .

## See Also

***[svgalib](https://linux.die.net/man/7/svgalib)** (7)* , ***[vgagl](https://linux.die.net/man/7/vgagl)** (7)* , ***svgalib.conf** (5)* , ***testgl** (1)* , ***[currentcontext](https://linux.die.net/man/3/currentcontext)** (3)* , ***[gl_clearscreen](https://linux.die.net/man/3/gl_clearscreen)** (3)* , ***[gl_getbox](https://linux.die.net/man/3/gl_getbox)** (3)* , ***[gl_putbox](https://linux.die.net/man/3/gl_putbox)** (3)* , ***[gl_putboxmask](https://linux.die.net/man/3/gl_putboxmask)** (3)* , ***[gl_putboxmaskcompiled](https://linux.die.net/man/3/gl_putboxmaskcompiled)** (3)* , ***[gl_putboxpart](https://linux.die.net/man/3/gl_putboxpart)** (3)* , ***[gl_scalebox](https://linux.die.net/man/3/gl_scalebox)** (3)* .

## Author

This manual page was edited by Michael Weller <[eowmob@exp-math.uni-essen.de](mailto:eowmob@exp-math.uni-essen.de)>. The exact source of the referenced demo as well as of the original documentation is unknown.

It is very likely that both are at least to some extent are due to Harm Hanemaayer <[H.Hanemaayer@inter.nl.net](mailto:H.Hanemaayer@inter.nl.net)>.

Occasionally this might be wrong. I hereby asked to be excused by the original author and will happily accept any additions or corrections to this first version of the svgalib manual.

## Referenced By

**[gl_bcircle](https://linux.die.net/man/3/gl_bcircle)** (3), **[gl_circle](https://linux.die.net/man/3/gl_circle)** (3), **[gl_copybox](https://linux.die.net/man/3/gl_copybox)** (3), **[gl_copyboxfromcontext](https://linux.die.net/man/3/gl_copyboxfromcontext)** (3), **[gl_copyscreen](https://linux.die.net/man/3/gl_copyscreen)** (3), **[gl_fillcircle](https://linux.die.net/man/3/gl_fillcircle)** (3), **[gl_hline](https://linux.die.net/man/3/gl_hline)** (3), **[gl_rgbcolor](https://linux.die.net/man/3/gl_rgbcolor)** (3), **[gl_setpixelrgb](https://linux.die.net/man/3/gl_setpixelrgb)** (3)