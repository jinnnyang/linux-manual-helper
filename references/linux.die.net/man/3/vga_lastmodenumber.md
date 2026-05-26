---
title: vga_lastmodenumber(3) - Linux man page
source: "https://linux.die.net/man/3/vga_lastmodenumber"
---

# vga_lastmodenumber(3) - Linux man page

## Name

vga_lastmodenumber - returns the last video mode number

## Synopsis

**#include <vga.h>**

**int vga_lastmodenumber(void);**

## Description

Returns the last video mode number. As video mode numbers start with 1 (0 is for textmode) this allows an application to scan through all possible modes portable with ***vga_modeinfo** (3)* .

For example the ***[vgatest](https://linux.die.net/man/6/vgatest)** (6)* demo does just that.

**#include <vga.h>** does include a **#define GLASTMODE vga_lastmodenumber()** .

## See Also

***[svgalib](https://linux.die.net/man/7/svgalib)** (7)* , ***[vgagl](https://linux.die.net/man/7/vgagl)** (7)* , ***[libvga.config](https://linux.die.net/man/5/libvga.config)** (5)* , ***[vgatest](https://linux.die.net/man/6/vgatest)** (6)* , ***[vga_hasmode](https://linux.die.net/man/3/vga_hasmode)** (3)* , ***vga_modeinfo** (3)* , ***[vga_setmode](https://linux.die.net/man/3/vga_setmode)** (3)* , ***vga_lastmodenumber** (3)* , ***[vga_getmodename](https://linux.die.net/man/3/vga_getmodename)** (3)* , ***[vga_getmodenumber](https://linux.die.net/man/3/vga_getmodenumber)** (3)*

## Author

This manual page was edited by Michael Weller <[eowmob@exp-math.uni-essen.de](mailto:eowmob@exp-math.uni-essen.de)>. The exact source of the referenced function as well as of the original documentation is unknown.

It is very likely that both are at least to some extent are due to Harm Hanemaayer <[H.Hanemaayer@inter.nl.net](mailto:H.Hanemaayer@inter.nl.net)>.

Occasionally this might be wrong. I hereby asked to be excused by the original author and will happily accept any additions or corrections to this first version of the svgalib manual.

## Referenced By

**[vga_getcurrentmode](https://linux.die.net/man/3/vga_getcurrentmode)** (3), **[vga_getdefaultmode](https://linux.die.net/man/3/vga_getdefaultmode)** (3), **[vga_getmodeinfo](https://linux.die.net/man/3/vga_getmodeinfo)** (3)