---
title: "gl_setclippingwindow(3): set clipping window - Linux man page"
source: "https://linux.die.net/man/3/gl_setclippingwindow"
---

# gl_setclippingwindow(3) - Linux man page

## Name

gl_setclippingwindow - set the clipping window

## Synopsis

**#include <vgagl.h>**

**void gl_setclippingwindow(int** *x1* **, int** *y1* **, int** *x2* **, int** *y2* **);**

## Description

Set the clipping window to the rectangle with top-left corner ( *x1* , *y1* ) and bottom-right corner ( *x2* , *y2* ) (inclusively).

## See Also

***[svgalib](https://linux.die.net/man/7/svgalib)** (7)* , ***[vgagl](https://linux.die.net/man/7/vgagl)** (7)* , ***svgalib.conf** (5)* , ***[threedkit](https://linux.die.net/man/7/threedkit)** (7)* , ***testgl** (1)* , ***[gl_disableclipping](https://linux.die.net/man/3/gl_disableclipping)** (3)* , ***[gl_enableclipping](https://linux.die.net/man/3/gl_enableclipping)** (3)* .

## Author

This manual page was edited by Michael Weller <[eowmob@exp-math.uni-essen.de](mailto:eowmob@exp-math.uni-essen.de)>. The exact source of the referenced demo as well as of the original documentation is unknown.

It is very likely that both are at least to some extent are due to Harm Hanemaayer <[H.Hanemaayer@inter.nl.net](mailto:H.Hanemaayer@inter.nl.net)>.

Occasionally this might be wrong. I hereby asked to be excused by the original author and will happily accept any additions or corrections to this first version of the svgalib manual.

## Referenced By

**[gl_bcircle](https://linux.die.net/man/3/gl_bcircle)** (3), **[gl_circle](https://linux.die.net/man/3/gl_circle)** (3), **[gl_fillcircle](https://linux.die.net/man/3/gl_fillcircle)** (3)