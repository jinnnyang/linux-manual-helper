---
title: vga_setdisplaystart(3) - Linux man page
source: "https://linux.die.net/man/3/vga_setdisplaystart"
---

# vga_setdisplaystart(3) - Linux man page

## Name

vga_setdisplaystart - set the display start address

## Synopsis

**#include <vga.h>**

**void vga_setdisplaystart(int** *a* **);**

## Description

Set the display start address to *a* , where the address is the number of pixels offset from the start of video memory, except for hicolor/truecolor modes, which use a unit of 1 byte. Can be used for page-flipping and virtual desktop scrolling. May not work properly for 16 color modes.

You should ensure that the memory displayed is actually available on the SVGA card (query memory size with ***vga_modeinfo** (3)* ) and ensure that it is saved by svgalib during console switches with ***[vga_claimvideomemory](https://linux.die.net/man/3/vga_claimvideomemory)** (3)* .

You may only set the bits of the display start address returned by ***vga_modeinfo** (3)* .

## See Also

***[svgalib](https://linux.die.net/man/7/svgalib)** (7)* , ***[vgagl](https://linux.die.net/man/7/vgagl)** (7)* , ***[libvga.config](https://linux.die.net/man/5/libvga.config)** (5)* , ***vga_modeinfo** (3)* , ***[vga_setlogicalwidth](https://linux.die.net/man/3/vga_setlogicalwidth)** (3)* , ***[vga_claimvideomemory](https://linux.die.net/man/3/vga_claimvideomemory)** (3)*

## Author

This manual page was edited by Michael Weller <[eowmob@exp-math.uni-essen.de](mailto:eowmob@exp-math.uni-essen.de)>. The exact source of the referenced function as well as of the original documentation is unknown.

It is very likely that both are at least to some extent are due to Harm Hanemaayer <[H.Hanemaayer@inter.nl.net](mailto:H.Hanemaayer@inter.nl.net)>.

Occasionally this might be wrong. I hereby asked to be excused by the original author and will happily accept any additions or corrections to this first version of the svgalib manual.

## Referenced By

**[gl_setdisplaystart](https://linux.die.net/man/3/gl_setdisplaystart)** (3), **[vga_accel](https://linux.die.net/man/3/vga_accel)** (3), **[vga_ext_set](https://linux.die.net/man/3/vga_ext_set)** (3), **[vga_getmodeinfo](https://linux.die.net/man/3/vga_getmodeinfo)** (3), **[vga_hlinelistblt](https://linux.die.net/man/3/vga_hlinelistblt)** (3)