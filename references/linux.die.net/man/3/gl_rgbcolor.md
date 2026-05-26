---
title: gl_rgbcolor(3) - Linux man page
source: "https://linux.die.net/man/3/gl_rgbcolor"
---

# gl_rgbcolor(3) - Linux man page

## Name

gl_rgbcolor - return pixel value corresponding to an rgb color

## Synopsis

**#include <vgagl.h>**

**int gl_rgbcolor(int** *r* **, int** *g* **, int** *b* **);**

## Description

Returns pixel value used in the current context that corresponds with the given color components. Used by ***setpixelrgb** (3)* .

## See Also

***[svgalib](https://linux.die.net/man/7/svgalib)** (7)* , ***[vgagl](https://linux.die.net/man/7/vgagl)** (7)* , ***svgalib.conf** (5)* , ***[threedkit](https://linux.die.net/man/7/threedkit)** (7)* , ***testgl** (1)* , ***[gl_circle](https://linux.die.net/man/3/gl_circle)** (3)* , ***[gl_clearscreen](https://linux.die.net/man/3/gl_clearscreen)** (3)* , ***[gl_fillbox](https://linux.die.net/man/3/gl_fillbox)** (3)* , ***[gl_hline](https://linux.die.net/man/3/gl_hline)** (3)* , ***[gl_line](https://linux.die.net/man/3/gl_line)** (3)* , ***[gl_setpixel](https://linux.die.net/man/3/gl_setpixel)** (3)* , ***[gl_setpixelrgb](https://linux.die.net/man/3/gl_setpixelrgb)** (3)* .

## Author

This manual page was edited by Michael Weller <[eowmob@exp-math.uni-essen.de](mailto:eowmob@exp-math.uni-essen.de)>. The exact source of the referenced demo as well as of the original documentation is unknown.

It is very likely that both are at least to some extent are due to Harm Hanemaayer <[H.Hanemaayer@inter.nl.net](mailto:H.Hanemaayer@inter.nl.net)>.

Occasionally this might be wrong. I hereby asked to be excused by the original author and will happily accept any additions or corrections to this first version of the svgalib manual.

## Referenced By

**[gl_copyboxfromcontext](https://linux.die.net/man/3/gl_copyboxfromcontext)** (3), **[gl_getpixel](https://linux.die.net/man/3/gl_getpixel)** (3), **[gl_getpixelrgb](https://linux.die.net/man/3/gl_getpixelrgb)** (3), **[gl_setrgbpalette](https://linux.die.net/man/3/gl_setrgbpalette)** (3)