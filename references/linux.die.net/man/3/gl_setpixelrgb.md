---
title: "gl_setpixelrgb(3): draw pixel - Linux man page"
source: "https://linux.die.net/man/3/gl_setpixelrgb"
---

# gl_setpixelrgb(3) - Linux man page

## Name

gl_setpixel, gl_setpixelrgb - draw a pixel

## Synopsis

**#include <vgagl.h>**

**void gl_setpixel(int** *x* **, int** *y* **, int** *c* **),**  
**void gl_setpixelrgb(int** *x* **, int** *y* **, int** *r* **, int** *g* **, int** *b* **);**

## Description

**gl_setpixel** draws a single pixel at position ( *x* , *y* ) in color *c* . The lower 8, 15, 16 or 24 bits of the color are significant, depending on the number of colors the current mode supports.

**gl_setpixelrgb** draws a single pixel at position ( *x* , *y* ) with color components *r* , *g* , and *b* , ranging from 0 to 255. In 256 color mode, only meaningful if the RGB palette is set ( ***[gl_setrgbpalette](https://linux.die.net/man/3/gl_setrgbpalette)** (3)* ).

## See Also

***[svgalib](https://linux.die.net/man/7/svgalib)** (7)* , ***[vgagl](https://linux.die.net/man/7/vgagl)** (7)* , ***svgalib.conf** (5)* , ***[threedkit](https://linux.die.net/man/7/threedkit)** (7)* , ***testgl** (1)* , ***[gl_circle](https://linux.die.net/man/3/gl_circle)** (3)* , ***[gl_fillbox](https://linux.die.net/man/3/gl_fillbox)** (3)* , ***[gl_hline](https://linux.die.net/man/3/gl_hline)** (3)* , ***[gl_line](https://linux.die.net/man/3/gl_line)** (3)* , ***[gl_rgbcolor](https://linux.die.net/man/3/gl_rgbcolor)** (3)* , ***[gl_setrgbpalette](https://linux.die.net/man/3/gl_setrgbpalette)** (3)* .

## Author

This manual page was edited by Michael Weller <[eowmob@exp-math.uni-essen.de](mailto:eowmob@exp-math.uni-essen.de)>. The exact source of the referenced demo as well as of the original documentation is unknown.

It is very likely that both are at least to some extent are due to Harm Hanemaayer <[H.Hanemaayer@inter.nl.net](mailto:H.Hanemaayer@inter.nl.net)>.

Occasionally this might be wrong. I hereby asked to be excused by the original author and will happily accept any additions or corrections to this first version of the svgalib manual.

## Referenced By

**[gl_bcircle](https://linux.die.net/man/3/gl_bcircle)** (3), **[gl_fillcircle](https://linux.die.net/man/3/gl_fillcircle)** (3), **[gl_getpixel](https://linux.die.net/man/3/gl_getpixel)** (3), **[gl_getpixelrgb](https://linux.die.net/man/3/gl_getpixelrgb)** (3)