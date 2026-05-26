---
title: vga_dumpregs(3) - Linux man page
source: "https://linux.die.net/man/3/vga_dumpregs"
---

# vga_dumpregs(3) - Linux man page

## Name

vga_dumpregs - dump the contents of the SVGA registers

## Synopsis

**#include <vga.h>**

**int vga_dumpregs(void);**

## Description

This function dumps the current values of all SVGA registers in a way which can by copied in a source file. This is for debugging purposes only.

## See Also

***[svgalib](https://linux.die.net/man/7/svgalib)** (7)* , ***[vgagl](https://linux.die.net/man/7/vgagl)** (7)* , ***[libvga.config](https://linux.die.net/man/5/libvga.config)** (5)* , ***[vga_init](https://linux.die.net/man/3/vga_init)** (3)* , ***vga_dumpregs** (3)* , ***[dumpreg](https://linux.die.net/man/1/dumpreg)** (1)*

## Author

This manual page was edited by Michael Weller <[eowmob@exp-math.uni-essen.de](mailto:eowmob@exp-math.uni-essen.de)>. The exact source of the referenced function as well as of the original documentation is unknown.

It is very likely that both are at least to some extent are due to Harm Hanemaayer <[H.Hanemaayer@inter.nl.net](mailto:H.Hanemaayer@inter.nl.net)>.

Occasionally this might be wrong. I hereby asked to be excused by the original author and will happily accept any additions or corrections to this first version of the svgalib manual.

## Referenced By

**[vga_gettextmoderegs](https://linux.die.net/man/3/vga_gettextmoderegs)** (3), **[vga_puttextfont](https://linux.die.net/man/3/vga_puttextfont)** (3)