---
title: vga_disabledriverreport(3) - Linux man page
source: "https://linux.die.net/man/3/vga_disabledriverreport"
---

# vga_disabledriverreport(3) - Linux man page

## Name

vga_disabledriverreport - makes svgalib not emit any startup messages

## Synopsis

**#include <vga.h>**

**void vga_disabledriverreport(void);**

## Description

Usually svgalib prints the name of the hardware detected or forced to the screen during startup. This and other informational messages are suppressed when **vga_disabledriverreport()** was called.

## See Also

***[svgalib](https://linux.die.net/man/7/svgalib)** (7)* , ***[vgagl](https://linux.die.net/man/7/vgagl)** (7)* , ***[libvga.config](https://linux.die.net/man/5/libvga.config)** (5)* , ***[vga_init](https://linux.die.net/man/3/vga_init)** (3)* , ***[vga_setmode](https://linux.die.net/man/3/vga_setmode)** (3)* , ***[vga_setchipset](https://linux.die.net/man/3/vga_setchipset)** (3)* , ***[vga_setchipsetandfeatures](https://linux.die.net/man/3/vga_setchipsetandfeatures)** (3)*

## Author

This manual page was edited by Michael Weller <[eowmob@exp-math.uni-essen.de](mailto:eowmob@exp-math.uni-essen.de)>. The exact source of the referenced function as well as of the original documentation is unknown.

It is very likely that both are at least to some extent are due to Harm Hanemaayer <[H.Hanemaayer@inter.nl.net](mailto:H.Hanemaayer@inter.nl.net)>.

Occasionally this might be wrong. I hereby asked to be excused by the original author and will happily accept any additions or corrections to this first version of the svgalib manual.