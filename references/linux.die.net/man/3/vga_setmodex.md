---
title: vga_setmodex(3) - Linux man page
source: "https://linux.die.net/man/3/vga_setmodex"
---

# vga_setmodex(3) - Linux man page

## Name

vga_setmodeX - try to set Mode X-like memory organization

## Synopsis

**#include <vga.h>**

**void vga_setmodeX(void);**

## Description

Try to enable Mode X-like memory organization for 256 color modes using up to 256K of memory like 320x200x256 and 640x400x256.

Modes like 320x240x256 etc. are Mode X-like by default. ***vga_modeinfo** (3)* lists which modes have Mode X memory layout.

A mode X like memory layout means that memory is organized in four pages ( ***set_page** (3)* ) and that the top most pixel 0,1,2,3 are the first pixel in pages 0,1,2,3. Pixels 4,5,6,7 are than the second pixels in pages 0,1,2,3.

The other, packed pixel, mode will have pixel 0,1,2,3 as pixel 0,1,2,3 in page 0 and so on. It will only use the next pages if the size of the first 64K page is exceeded. Most SVGA 256 color modes work this way.

This is not guaranteed to work. Probably a new mode should be defined for planar 320x200x256.

## See Also

***[svgalib](https://linux.die.net/man/7/svgalib)** (7)* , ***[vgagl](https://linux.die.net/man/7/vgagl)** (7)* , ***[libvga.config](https://linux.die.net/man/5/libvga.config)** (5)* , ***[vgatest](https://linux.die.net/man/6/vgatest)** (6)* , ***[vga_getmodeinfo](https://linux.die.net/man/3/vga_getmodeinfo)** (3)* , ***[vga_setmode](https://linux.die.net/man/3/vga_setmode)** (3)* , ***[vga_setpage](https://linux.die.net/man/3/vga_setpage)** (3)* ,

## Author

This manual page was edited by Michael Weller <[eowmob@exp-math.uni-essen.de](mailto:eowmob@exp-math.uni-essen.de)>. The exact source of the referenced function as well as of the original documentation is unknown.

It is very likely that both are at least to some extent are due to Harm Hanemaayer <[H.Hanemaayer@inter.nl.net](mailto:H.Hanemaayer@inter.nl.net)>.

Occasionally this might be wrong. I hereby asked to be excused by the original author and will happily accept any additions or corrections to this first version of the svgalib manual.

## Referenced By

**[vga_copytoplanar16](https://linux.die.net/man/3/vga_copytoplanar16)** (3), **[vga_copytoplanar256](https://linux.die.net/man/3/vga_copytoplanar256)** (3), **[vga_copytoplane](https://linux.die.net/man/3/vga_copytoplane)** (3)