---
title: "gl_setpalettecolors(3): set color - Linux man page"
source: "https://linux.die.net/man/3/gl_setpalettecolors"
---

# gl_setpalettecolors(3) - Linux man page

## Name

gl_setpalettecolor, gl_setpalettecolors, gl_setpalette - set the color

palette

## Synopsis

**#include <vgagl.h>**

**void gl_setpalettecolor(int** *c* **, int** *r* **, int** *g* **, int** *b* **);**  
**void gl_setpalettecolors(int** *s* **, int** *n* **, void *** *sp* **);**  
**void gl_setpalette(void *** *sp* **);**

## Description

**gl_setpalettecolor** sets red, green and blue values (in the range 0 - 63) of color *c* from the color-lookup-table to *r* , *g* and *b* .

**gl_setpalettecolors** sets RGB values of *n* colors starting at *s* , which are stored as a table of groups of three bytes each at *sp* .

**gl_setpalette** is equivalent to **setpalettecolors(0, 256,** sp **).**

***[vga_ext_set](https://linux.die.net/man/3/vga_ext_set)** (3)* might change the range of the colors to be set to 0 - 255.

## See Also

***[svgalib](https://linux.die.net/man/7/svgalib)** (7)* , ***[vgagl](https://linux.die.net/man/7/vgagl)** (7)* , ***svgalib.conf** (5)* , ***[threedkit](https://linux.die.net/man/7/threedkit)** (7)* , ***testgl** (1)* , ***[vga_ext_set](https://linux.die.net/man/3/vga_ext_set)** (3)* , ***[gl_getpalette](https://linux.die.net/man/3/gl_getpalette)** (3)* , ***[gl_getpalettecolor](https://linux.die.net/man/3/gl_getpalettecolor)** (3)* , ***[gl_getpalettecolors](https://linux.die.net/man/3/gl_getpalettecolors)** (3)* .

## Author

This manual page was edited by Michael Weller <[eowmob@exp-math.uni-essen.de](mailto:eowmob@exp-math.uni-essen.de)>. The exact source of the referenced demo as well as of the original documentation is unknown.

It is very likely that both are at least to some extent are due to Harm Hanemaayer <[H.Hanemaayer@inter.nl.net](mailto:H.Hanemaayer@inter.nl.net)>.

Occasionally this might be wrong. I hereby asked to be excused by the original author and will happily accept any additions or corrections to this first version of the svgalib manual.

## Referenced By

**[gl_bcircle](https://linux.die.net/man/3/gl_bcircle)** (3), **[gl_circle](https://linux.die.net/man/3/gl_circle)** (3), **[gl_fillcircle](https://linux.die.net/man/3/gl_fillcircle)** (3), **[gl_getpixel](https://linux.die.net/man/3/gl_getpixel)** (3), **[gl_setrgbpalette](https://linux.die.net/man/3/gl_setrgbpalette)** (3)