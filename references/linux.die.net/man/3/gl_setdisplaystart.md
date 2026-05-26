---
title: gl_setdisplaystart(3) - Linux man page
source: "https://linux.die.net/man/3/gl_setdisplaystart"
---

# gl_setdisplaystart(3) - Linux man page

## Name

gl_setdisplaystart - set the start of the screen are displayed

## Synopsis

**#include <vgagl.h>**

**vga gl_setdisplaystart(int** *x* **, int** *y* **);**

## Description

Set the physical display start address to the pixel at ( *x* , *y* ).

Can be used for hardware scrolling, or for page flipping (e.g. **setdisplaystart(0, HEIGHT)** displays from the second page). Make sure the scanline width ( **BYTEWIDTH** ) in bytes of the current context corresponds with the physical screen.

Note also that the display start cannot be set to completely arbitrary points, see ***[vga_setdisplaystart](https://linux.die.net/man/3/vga_setdisplaystart)** (3)* .

## See Also

***[svgalib](https://linux.die.net/man/7/svgalib)** (7)* , ***[vgagl](https://linux.die.net/man/7/vgagl)** (7)* , ***svgalib.conf** (5)* , ***[threedkit](https://linux.die.net/man/7/threedkit)** (7)* , ***testgl** (1)* , ***[vga_setdisplaystart](https://linux.die.net/man/3/vga_setdisplaystart)** (3)* , ***[gl_copyscreen](https://linux.die.net/man/3/gl_copyscreen)** (3)* , ***[gl_setscreenoffset](https://linux.die.net/man/3/gl_setscreenoffset)** (3)* .

## Author

This manual page was edited by Michael Weller <[eowmob@exp-math.uni-essen.de](mailto:eowmob@exp-math.uni-essen.de)>. The exact source of the referenced demo as well as of the original documentation is unknown.

It is very likely that both are at least to some extent are due to Harm Hanemaayer <[H.Hanemaayer@inter.nl.net](mailto:H.Hanemaayer@inter.nl.net)>.

Occasionally this might be wrong. I hereby asked to be excused by the original author and will happily accept any additions or corrections to this first version of the svgalib manual.

## Referenced By

**[gl_setcontextwidth](https://linux.die.net/man/3/gl_setcontextwidth)** (3)