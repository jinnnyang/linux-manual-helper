---
title: "gl_hline(3): draw horizontal line - Linux man page"
source: "https://linux.die.net/man/3/gl_hline"
---

# gl_hline(3) - Linux man page

## Name

gl_hline - draw a horizontal line

## Synopsis

**#include <vgagl.h>**

**void gl_hline(int** *x1* **, int** *y* **, int** *x2* **, int** *c* **);**

## Description

Draw a horizontal line from point ( *x1* , *y* ) to ( *x2* , *y* ) in color *c* . x1 must not be larger than x2. If x2<x1 the function does nothing.

## See Also

***[svgalib](https://linux.die.net/man/7/svgalib)** (7)* , ***[vgagl](https://linux.die.net/man/7/vgagl)** (7)* , ***svgalib.conf** (5)* , ***[threedkit](https://linux.die.net/man/7/threedkit)** (7)* , ***testgl** (1)* , ***plane** (1)* , ***wrapdemo** (1)* , ***[gl_circle](https://linux.die.net/man/3/gl_circle)** (3)* , ***[gl_clearscreen](https://linux.die.net/man/3/gl_clearscreen)** (3)* , ***[gl_fillbox](https://linux.die.net/man/3/gl_fillbox)** (3)* , ***[gl_line](https://linux.die.net/man/3/gl_line)** (3)* , ***[gl_setpixel](https://linux.die.net/man/3/gl_setpixel)** (3)* , ***[gl_setpixelrgb](https://linux.die.net/man/3/gl_setpixelrgb)** (3)* , ***[gl_setwritemode](https://linux.die.net/man/3/gl_setwritemode)** (3)* .

## Author

This manual page was edited by Michael Weller <[eowmob@exp-math.uni-essen.de](mailto:eowmob@exp-math.uni-essen.de)>. The exact source of the referenced demo as well as of the original documentation is unknown.

It is very likely that both are at least to some extent are due to Harm Hanemaayer <[H.Hanemaayer@inter.nl.net](mailto:H.Hanemaayer@inter.nl.net)>.

Occasionally this might be wrong. I hereby asked to be excused by the original author and will happily accept any additions or corrections to this first version of the svgalib manual.

## Referenced By

**[gl_bcircle](https://linux.die.net/man/3/gl_bcircle)** (3), **[gl_fillcircle](https://linux.die.net/man/3/gl_fillcircle)** (3), **[gl_rgbcolor](https://linux.die.net/man/3/gl_rgbcolor)** (3)