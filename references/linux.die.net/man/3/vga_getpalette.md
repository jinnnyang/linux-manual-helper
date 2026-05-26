---
title: "vga_getpalette(3): color in color lookup table - Linux man page"
source: "https://linux.die.net/man/3/vga_getpalette"
---

# vga_getpalette(3) - Linux man page

## Name

vga_getpalette - get a color in the color lookup table

## Synopsis

**#include <vga.h>**

**void vga_getpalette(int** *index* **, int *** *r* **, int *** *g* **, int *** *b* **);**

## Description

Get the color with index *index* and store its RGB values at **r* , **g* , and **b* , each in the range 0 - 63. This function is only sensible in 16 or 256 color modes. It returns which color all **vga_setcolor(** *index* **)** drawn pixels actually refer to.

If the **VGA_CLUT8** feature is set for the current mode with ***[vga_ext_set](https://linux.die.net/man/3/vga_ext_set)** (3)* the **r* , **g* , and **b* values are in the range 0 - 255.

## See Also

***[svgalib](https://linux.die.net/man/7/svgalib)** (7)* , ***[vgagl](https://linux.die.net/man/7/vgagl)** (7)* , ***[libvga.config](https://linux.die.net/man/5/libvga.config)** (5)* , ***[vgatest](https://linux.die.net/man/6/vgatest)** (6)* , ***[vga_ext_set](https://linux.die.net/man/3/vga_ext_set)** (3)* , ***[vga_setpalvec](https://linux.die.net/man/3/vga_setpalvec)** (3)* , ***[vga_setpalette](https://linux.die.net/man/3/vga_setpalette)** (3)* , ***[vga_getpalvec](https://linux.die.net/man/3/vga_getpalvec)** (3)* , ***[vga_setrgbcolor](https://linux.die.net/man/3/vga_setrgbcolor)** (3)* , ***[vga_setcolor](https://linux.die.net/man/3/vga_setcolor)** (3)* , ***[vga_setegacolor](https://linux.die.net/man/3/vga_setegacolor)** (3)*

## Author

This manual page was edited by Michael Weller <[eowmob@exp-math.uni-essen.de](mailto:eowmob@exp-math.uni-essen.de)>. The exact source of the referenced function as well as of the original documentation is unknown.

It is very likely that both are at least to some extent are due to Harm Hanemaayer <[H.Hanemaayer@inter.nl.net](mailto:H.Hanemaayer@inter.nl.net)>.

Occasionally this might be wrong. I hereby asked to be excused by the original author and will happily accept any additions or corrections to this first version of the svgalib manual.

## Referenced By

**[vga_white](https://linux.die.net/man/3/vga_white)** (3)