---
title: gl_getpixelrgb(3) - Linux man page
source: "https://linux.die.net/man/3/gl_getpixelrgb"
---

# gl_getpixelrgb(3) - Linux man page

## Name

gl_getpixelrgb - store color components of a pixel

## Synopsis

**#include <vgagl.h>**

**void gl_getpixelrgb(int** *x* **, int** *y* **, int *** *r* **, int *** *g* **, int *** *b* **);**

## Description

Store color components from pixel at ( *x* , *y* ) ranging from 0 to 255 into integers pointed to by *r* , *g* and *b* .

## See Also

***[svgalib](https://linux.die.net/man/7/svgalib)** (7)* , ***[vgagl](https://linux.die.net/man/7/vgagl)** (7)* , ***svgalib.conf** (5)* , ***[threedkit](https://linux.die.net/man/7/threedkit)** (7)* , ***testgl** (1)* , ***plane** (1)* , ***wrapdemo** (1)* , ***[gl_getpixel](https://linux.die.net/man/3/gl_getpixel)** (3)* , ***[gl_rgbcolor](https://linux.die.net/man/3/gl_rgbcolor)** (3)* , ***[gl_setpixel](https://linux.die.net/man/3/gl_setpixel)** (3)* , ***[gl_setpixelrgb](https://linux.die.net/man/3/gl_setpixelrgb)** (3)* .

## Author

This manual page was edited by Michael Weller <[eowmob@exp-math.uni-essen.de](mailto:eowmob@exp-math.uni-essen.de)>. The exact source of the referenced demo as well as of the original documentation is unknown.

It is very likely that both are at least to some extent are due to Harm Hanemaayer <[H.Hanemaayer@inter.nl.net](mailto:H.Hanemaayer@inter.nl.net)>.

Occasionally this might be wrong. I hereby asked to be excused by the original author and will happily accept any additions or corrections to this first version of the svgalib manual.

## Referenced By

**[gl_setrgbpalette](https://linux.die.net/man/3/gl_setrgbpalette)** (3)