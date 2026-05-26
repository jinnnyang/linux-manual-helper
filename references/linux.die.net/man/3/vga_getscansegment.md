---
title: vga_getscansegment(3) - Linux man page
source: "https://linux.die.net/man/3/vga_getscansegment"
---

# vga_getscansegment(3) - Linux man page

## Name

vga_getscansegment - get a list of consecutive pixel values

## Synopsis

**#include <vga.h>**

**int vga_getscansegment(unsigned char *** *colors* **, int** *x* **, int** *y* **, int** *length* **);**

## Description

The direct opposite of vga_drawscansegment(). The line of *length* pixels starting at **(** *x* **,** *y* **)** is not drawn but instead the colorvalues are taken from the screen and copied into *color* **[0] ..** *color* **[** *length* **- 1].** Svgalib versions was introduced in version 1.2.10. In high/truecolor modes, the length must be given in bytes, not pixels.

## See Also

***[svgalib](https://linux.die.net/man/7/svgalib)** (7)* , ***[vgagl](https://linux.die.net/man/7/vgagl)** (7)* , ***[libvga.config](https://linux.die.net/man/5/libvga.config)** (5)* , ***[vga_clear](https://linux.die.net/man/3/vga_clear)** (3)* , ***[vga_drawpixel](https://linux.die.net/man/3/vga_drawpixel)** (3)* , ***[vga_drawline](https://linux.die.net/man/3/vga_drawline)** (3)* , ***[vga_getpixel](https://linux.die.net/man/3/vga_getpixel)** (3)* , ***[vga_drawscanline](https://linux.die.net/man/3/vga_drawscanline)** (3)* , ***[vga_drawscansegment](https://linux.die.net/man/3/vga_drawscansegment)** (3)*

## Author

This manual page was edited by Michael Weller <[eowmob@exp-math.uni-essen.de](mailto:eowmob@exp-math.uni-essen.de)>. The referenced function and its documentation are due to Bill Randle <[billr@master.CNA.TEK.COM](mailto:billr@master.cna.tek.com)>.

## Referenced By

**[vga_flip](https://linux.die.net/man/3/vga_flip)** (3)