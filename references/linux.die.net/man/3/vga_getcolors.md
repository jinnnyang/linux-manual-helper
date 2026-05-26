---
title: vga_getcolors(3) - Linux man page
source: "https://linux.die.net/man/3/vga_getcolors"
---

# vga_getcolors(3) - Linux man page

## Name

vga_getxdim, vga_getydim, vga_getcolors - return the current screen resolution

## Synopsis

**#include <vga.h>**

**int vga_getxdim(void);**  
**int vga_getydim(void);**  
**int vga_getcolors(void);**

## Description

These function return the currently selected screen resolution resp. number of displayable colors.

## See Also

***[svgalib](https://linux.die.net/man/7/svgalib)** (7)* , ***[vgagl](https://linux.die.net/man/7/vgagl)** (7)* , ***[libvga.config](https://linux.die.net/man/5/libvga.config)** (5)* , ***[vga_setmode](https://linux.die.net/man/3/vga_setmode)** (3)* , ***vga_getcurrentode** (3)* , ***[vga_getmodeinfo](https://linux.die.net/man/3/vga_getmodeinfo)** (3)* , ***[vga_getgraphmem](https://linux.die.net/man/3/vga_getgraphmem)** (3)*

## Author

This manual page was edited by Michael Weller <[eowmob@exp-math.uni-essen.de](mailto:eowmob@exp-math.uni-essen.de)>. The exact source of the referenced function as well as of the original documentation is unknown.

It is very likely that both are at least to some extent are due to Harm Hanemaayer <[H.Hanemaayer@inter.nl.net](mailto:H.Hanemaayer@inter.nl.net)>.

Occasionally this might be wrong. I hereby asked to be excused by the original author and will happily accept any additions or corrections to this first version of the svgalib manual.