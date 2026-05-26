---
title: vga_hasmode(3) - Linux man page
source: "https://linux.die.net/man/3/vga_hasmode"
---

# vga_hasmode(3) - Linux man page

## Name

vga_hasmode - returns if a video mode is supported

## Synopsis

**#include <vga.h>**

**int vga_hasmode(int** *mode* **);**

## Description

The function returns a non-zero value if the given *mode* is supported and 0 else. See ***[vga_setmode](https://linux.die.net/man/3/vga_setmode)** (3)* for a list of predefined *mode* values and their meaning. ***vga_modeinfo** (3)* can be used to find out details about the specific mode.

## See Also

***[svgalib](https://linux.die.net/man/7/svgalib)** (7)* , ***[vgagl](https://linux.die.net/man/7/vgagl)** (7)* , ***[libvga.config](https://linux.die.net/man/5/libvga.config)** (5)* , ***[vgatest](https://linux.die.net/man/6/vgatest)** (6)* , ***vga_modeinfo** (3)* , ***[vga_setmode](https://linux.die.net/man/3/vga_setmode)** (3)* , ***[vga_lastmodenumber](https://linux.die.net/man/3/vga_lastmodenumber)** (3)* , ***[vga_getmodename](https://linux.die.net/man/3/vga_getmodename)** (3)* , ***[vga_getmodenumber](https://linux.die.net/man/3/vga_getmodenumber)** (3) **[vga_getcurrentmode](https://linux.die.net/man/3/vga_getcurrentmode)** (3)*

## Author

This manual page was edited by Michael Weller <[eowmob@exp-math.uni-essen.de](mailto:eowmob@exp-math.uni-essen.de)>. The exact source of the referenced function as well as of the original documentation is unknown.

It is very likely that both are at least to some extent are due to Harm Hanemaayer <[H.Hanemaayer@inter.nl.net](mailto:H.Hanemaayer@inter.nl.net)>.

Occasionally this might be wrong. I hereby asked to be excused by the original author and will happily accept any additions or corrections to this first version of the svgalib manual.

## Referenced By

**[vga_getdefaultmode](https://linux.die.net/man/3/vga_getdefaultmode)** (3), **[vga_getmodeinfo](https://linux.die.net/man/3/vga_getmodeinfo)** (3), **[vga_getmonitortype](https://linux.die.net/man/3/vga_getmonitortype)** (3)