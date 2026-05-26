---
title: "vga_setcolor(3): set current color - Linux man page"
source: "https://linux.die.net/man/3/vga_setcolor"
---

# vga_setcolor(3) - Linux man page

## Name

vga_setcolor - set the current color

## Synopsis

**#include <vga.h>**

**void vga_setcolor(int** *color* **);**

## Description

Set the current color to *color* . You may only use **vga_setcolor()** in 256 or less color modes. For the other modes you must use ***[vga_setrgbcolor](https://linux.die.net/man/3/vga_setrgbcolor)** (3)* instead.

The color is used by ***[vga_drawpixel](https://linux.die.net/man/3/vga_drawpixel)** (3)* and ***[vga_drawline](https://linux.die.net/man/3/vga_drawline)** (3)* .

The ***[fun](https://linux.die.net/man/6/fun)** (6)* and ***[vgatest](https://linux.die.net/man/6/vgatest)** (6)* demos show the basic use of this function.

## See Also

***[svgalib](https://linux.die.net/man/7/svgalib)** (7)* , ***[vgagl](https://linux.die.net/man/7/vgagl)** (7)* , ***[libvga.config](https://linux.die.net/man/5/libvga.config)** (5)* , ***[fun](https://linux.die.net/man/6/fun)** (6)* , ***[vgatest](https://linux.die.net/man/6/vgatest)** (6)* , ***[vga_setrgbcolor](https://linux.die.net/man/3/vga_setrgbcolor)** (3)* , ***[vga_setegacolor](https://linux.die.net/man/3/vga_setegacolor)** (3)* , ***[vga_drawpixel](https://linux.die.net/man/3/vga_drawpixel)** (3)* , ***[vga_drawline](https://linux.die.net/man/3/vga_drawline)** (3)*

## Author

This manual page was edited by Michael Weller <[eowmob@exp-math.uni-essen.de](mailto:eowmob@exp-math.uni-essen.de)>. The exact source of the referenced function as well as of the original documentation is unknown.

It is very likely that both are at least to some extent are due to Harm Hanemaayer <[H.Hanemaayer@inter.nl.net](mailto:H.Hanemaayer@inter.nl.net)>.

Occasionally this might be wrong. I hereby asked to be excused by the original author and will happily accept any additions or corrections to this first version of the svgalib manual.

## Referenced By

**[vga_clear](https://linux.die.net/man/3/vga_clear)** (3), **[vga_getpalette](https://linux.die.net/man/3/vga_getpalette)** (3), **[vga_getpalvec](https://linux.die.net/man/3/vga_getpalvec)** (3), **[vga_runinbackground](https://linux.die.net/man/3/vga_runinbackground)** (3), **[vga_setpalette](https://linux.die.net/man/3/vga_setpalette)** (3), **[vga_setpalvec](https://linux.die.net/man/3/vga_setpalvec)** (3), **[vga_white](https://linux.die.net/man/3/vga_white)** (3)