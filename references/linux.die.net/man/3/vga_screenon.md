---
title: vga_screenon(3) - Linux man page
source: "https://linux.die.net/man/3/vga_screenon"
---

# vga_screenon(3) - Linux man page

## Name

vga_screenoff, vga_screenon - turn generation of the video signal on or off

## Synopsis

**#include <vga.h>**

**int vga_screenoff(void);**  
**int vga_screenon(void);**

## Description

The functions turn the generation of the video signal on or off. On some video boards, SVGA memory access is faster when no video signal is generated. On the other hand, not all boards allow to disable it (at least not in all modes).

The functions always return 0 (on which you should probably not really rely).

## See Also

***[svgalib](https://linux.die.net/man/7/svgalib)** (7)* , ***[vgagl](https://linux.die.net/man/7/vgagl)** (7)* , ***[libvga.config](https://linux.die.net/man/5/libvga.config)** (5)* , ***[vga_init](https://linux.die.net/man/3/vga_init)** (3)* , ***[vga_setmode](https://linux.die.net/man/3/vga_setmode)** (3)* , ***[vga_clear](https://linux.die.net/man/3/vga_clear)** (3)* ,

## Author

This manual page was edited by Michael Weller <[eowmob@exp-math.uni-essen.de](mailto:eowmob@exp-math.uni-essen.de)>. The exact source of the referenced function as well as of the original documentation is unknown.

It is very likely that both are at least to some extent are due to Harm Hanemaayer <[H.Hanemaayer@inter.nl.net](mailto:H.Hanemaayer@inter.nl.net)>.

Occasionally this might be wrong. I hereby asked to be excused by the original author and will happily accept any additions or corrections to this first version of the svgalib manual.

## Referenced By

**[vga_runinbackground](https://linux.die.net/man/3/vga_runinbackground)** (3)