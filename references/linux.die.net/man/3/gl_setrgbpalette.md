---
title: "gl_setrgbpalette(3): set 256-color RGB palette - Linux man page"
source: "https://linux.die.net/man/3/gl_setrgbpalette"
---

# gl_setrgbpalette(3) - Linux man page

## Name

gl_setrgbpalette - set a 256-color RGB palette

## Synopsis

**#include <vgagl.h>**

**void gl_setrgbpalette(void)**

## Description

Sets 256-color RGB palette (bits 0 - 2 blue, 3 - 5 green, 6 - 7 red).

Call this prior to using ***[gl_getpixelrgb](https://linux.die.net/man/3/gl_getpixelrgb)** (3)* , ***[gl_rgbcolor](https://linux.die.net/man/3/gl_rgbcolor)** (3)* , or ***[gl_setpixelrgb](https://linux.die.net/man/3/gl_setpixelrgb)** (3)* in 256 color modes.

## See Also

***[svgalib](https://linux.die.net/man/7/svgalib)** (7)* , ***[vgagl](https://linux.die.net/man/7/vgagl)** (7)* , ***svgalib.conf** (5)* , ***[threedkit](https://linux.die.net/man/7/threedkit)** (7)* , ***testgl** (1)* , ***plane** (1)* , ***wrapdemo** (1)* , ***[gl_getpixelrgb](https://linux.die.net/man/3/gl_getpixelrgb)** (3)* , ***[gl_rgbcolor](https://linux.die.net/man/3/gl_rgbcolor)** (3)* , ***[gl_setpalette](https://linux.die.net/man/3/gl_setpalette)** (3)* , ***[gl_setpalettecolor](https://linux.die.net/man/3/gl_setpalettecolor)** (3)* , ***[gl_setpalettecolors](https://linux.die.net/man/3/gl_setpalettecolors)** (3)* , ***[gl_setpixelrgb](https://linux.die.net/man/3/gl_setpixelrgb)** (3)* .

## Author

This manual page was edited by Michael Weller <[eowmob@exp-math.uni-essen.de](mailto:eowmob@exp-math.uni-essen.de)>. The exact source of the referenced demo as well as of the original documentation is unknown.

It is very likely that both are at least to some extent are due to Harm Hanemaayer <[H.Hanemaayer@inter.nl.net](mailto:H.Hanemaayer@inter.nl.net)>.

Occasionally this might be wrong. I hereby asked to be excused by the original author and will happily accept any additions or corrections to this first version of the svgalib manual.

## Referenced By

**[gl_bcircle](https://linux.die.net/man/3/gl_bcircle)** (3), **[gl_circle](https://linux.die.net/man/3/gl_circle)** (3), **[gl_fillcircle](https://linux.die.net/man/3/gl_fillcircle)** (3)