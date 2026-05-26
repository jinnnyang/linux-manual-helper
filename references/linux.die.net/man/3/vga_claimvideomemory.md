---
title: vga_claimvideomemory(3) - Linux man page
source: "https://linux.die.net/man/3/vga_claimvideomemory"
---

# vga_claimvideomemory(3) - Linux man page

## Name

vga_claimvideomemory - declare the amount of video memory used

## Synopsis

**#include <vga.h>**

**int vga_claimvideomemory(int** *m* **);**

## Description

Declare the amount of video memory in bytes that is to be saved when temporarily switching to textmode. Returns nonzero if the amount is not available. Defaults to one screen when a mode is set. Use this if you are using more than one screen of video memory.

## See Also

***[svgalib](https://linux.die.net/man/7/svgalib)** (7)* , ***[vgagl](https://linux.die.net/man/7/vgagl)** (7)* , ***[libvga.config](https://linux.die.net/man/5/libvga.config)** (5)* , ***[vga_getmodeinfo](https://linux.die.net/man/3/vga_getmodeinfo)** (3)* , ***[vga_init](https://linux.die.net/man/3/vga_init)** (3)* , ***[vga_setmode](https://linux.die.net/man/3/vga_setmode)** (3)* ,

## Author

This manual page was edited by Michael Weller <[eowmob@exp-math.uni-essen.de](mailto:eowmob@exp-math.uni-essen.de)>. The exact source of the referenced function as well as of the original documentation is unknown.

It is very likely that both are at least to some extent are due to Harm Hanemaayer <[H.Hanemaayer@inter.nl.net](mailto:H.Hanemaayer@inter.nl.net)>.

Occasionally this might be wrong. I hereby asked to be excused by the original author and will happily accept any additions or corrections to this first version of the svgalib manual.

## Referenced By

**[vga_getgraphmem](https://linux.die.net/man/3/vga_getgraphmem)** (3), **[vga_setdisplaystart](https://linux.die.net/man/3/vga_setdisplaystart)** (3), **[vga_setlogicalwidth](https://linux.die.net/man/3/vga_setlogicalwidth)** (3), **[vga_setreadpage](https://linux.die.net/man/3/vga_setreadpage)** (3), **[vga_setwritepage](https://linux.die.net/man/3/vga_setwritepage)** (3)