---
title: "gl_getpixel(3): return color of pixel - Linux man page"
source: "https://linux.die.net/man/3/gl_getpixel"
---

# gl_getpixel(3) - Linux man page

## Name

gl_getpixel - return the color of a pixel

## Synopsis

**#include <vgagl.h>**

**int gl_getpixel(int** *x* **, int** *y* **);**

## Description

Returns the color of pixel at position ( *x* , *y* ) in the format used in the screen memory.

The color -1 is returned for points outside the clipping window.

## See Also

***[svgalib](https://linux.die.net/man/7/svgalib)** (7)* , ***[vgagl](https://linux.die.net/man/7/vgagl)** (7)* , ***svgalib.conf** (5)* , ***[threedkit](https://linux.die.net/man/7/threedkit)** (7)* , ***testgl** (1)* , ***[gl_getbox](https://linux.die.net/man/3/gl_getbox)** (3)* , ***[gl_getpalette](https://linux.die.net/man/3/gl_getpalette)** (3)* , ***[gl_getpalettecolor](https://linux.die.net/man/3/gl_getpalettecolor)** (3)* , ***[gl_getpalettecolors](https://linux.die.net/man/3/gl_getpalettecolors)** (3)* , ***[gl_getpixelrgb](https://linux.die.net/man/3/gl_getpixelrgb)** (3)* , ***[gl_rgbcolor](https://linux.die.net/man/3/gl_rgbcolor)** (3)* , ***[gl_setpalette](https://linux.die.net/man/3/gl_setpalette)** (3)* , ***[gl_setpalettecolor](https://linux.die.net/man/3/gl_setpalettecolor)** (3)* , ***[gl_setpalettecolors](https://linux.die.net/man/3/gl_setpalettecolors)** (3)* , ***[gl_setpixel](https://linux.die.net/man/3/gl_setpixel)** (3)* , ***[gl_setpixelrgb](https://linux.die.net/man/3/gl_setpixelrgb)** (3)* .

## Author

This manual page was edited by Michael Weller <[eowmob@exp-math.uni-essen.de](mailto:eowmob@exp-math.uni-essen.de)>. The exact source of the referenced demo as well as of the original documentation is unknown.

It is very likely that both are at least to some extent are due to Harm Hanemaayer <[H.Hanemaayer@inter.nl.net](mailto:H.Hanemaayer@inter.nl.net)>.

Occasionally this might be wrong. I hereby asked to be excused by the original author and will happily accept any additions or corrections to this first version of the svgalib manual.