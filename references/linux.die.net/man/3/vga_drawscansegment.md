---
title: vga_drawscansegment(3) - Linux man page
source: "https://linux.die.net/man/3/vga_drawscansegment"
---

# vga_drawscansegment(3) - Linux man page

## Name

vga_drawscansegment - draw a horizontal line of pixels

## Synopsis

**#include <vga.h>**

**int vga_drawscansegment(unsigned char *** *colors* **, int** *x* **, int** *y* **, int** *length* **);**

## Description

draws a horizontal line of *length* pixels starting at position **(** *x* **,** *y* **).** The colors drawn are taken from *color* **[0] ..** *color* **[** *length* **- 1].** Svgalib versions prior to 1.2.10 required *x* , *y* , and *length* to be multiples of 8. This is no longer true. In high/truecolor modes, the length must be given in bytes, not pixels.

## See Also

***[svgalib](https://linux.die.net/man/7/svgalib)** (7)* , ***[vgagl](https://linux.die.net/man/7/vgagl)** (7)* , ***[libvga.config](https://linux.die.net/man/5/libvga.config)** (5)* , ***[vga_clear](https://linux.die.net/man/3/vga_clear)** (3)* , ***[vga_drawpixel](https://linux.die.net/man/3/vga_drawpixel)** (3)* , ***[vga_drawline](https://linux.die.net/man/3/vga_drawline)** (3)* , ***[vga_getpixel](https://linux.die.net/man/3/vga_getpixel)** (3)* , ***[vga_drawscanline](https://linux.die.net/man/3/vga_drawscanline)** (3)* , ***[vga_getscansegment](https://linux.die.net/man/3/vga_getscansegment)** (3)*

## Author

This manual page was edited by Michael Weller <[eowmob@exp-math.uni-essen.de](mailto:eowmob@exp-math.uni-essen.de)>. The exact source of the referenced function as well as of the original documentation is unknown.

It is very likely that both are at least to some extent are due to Harm Hanemaayer <[H.Hanemaayer@inter.nl.net](mailto:H.Hanemaayer@inter.nl.net)>.

Occasionally this might be wrong. I hereby asked to be excused by the original author and will happily accept any additions or corrections to this first version of the svgalib manual.

## Referenced By

**[vga_copytoplanar16](https://linux.die.net/man/3/vga_copytoplanar16)** (3), **[vga_copytoplanar256](https://linux.die.net/man/3/vga_copytoplanar256)** (3), **[vga_copytoplane](https://linux.die.net/man/3/vga_copytoplane)** (3), **[vga_flip](https://linux.die.net/man/3/vga_flip)** (3)