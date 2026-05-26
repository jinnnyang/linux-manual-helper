---
title: vga_oktowrite(3) - Linux man page
source: "https://linux.die.net/man/3/vga_oktowrite"
---

# vga_oktowrite(3) - Linux man page

## Name

vga_oktowrite - indicates whether the program has direct access to the SVGA

## Synopsis

**#include <vga.h>**

**int vga_oktowrite(void);**

## Description

Indicates whether the program is in the console currently visible on the screen, that is, whether it is OK to write to video memory (if running in the background has been allowed with the function above). Note that this is not entirely safe, since a console switch interrupt may occur during a video operation. It is best to avoid this function.

Usually your program will be suspended when it has no access to the screen but see ***[vga_runinbackground](https://linux.die.net/man/3/vga_runinbackground)** (3)* for an alternative.

## See Also

***[svgalib](https://linux.die.net/man/7/svgalib)** (7)* , ***[vgagl](https://linux.die.net/man/7/vgagl)** (7)* , ***[libvga.config](https://linux.die.net/man/5/libvga.config)** (5)* , ***[bg_test](https://linux.die.net/man/6/bg_test)** (6)* , ***[vga_runinbackground](https://linux.die.net/man/3/vga_runinbackground)** (3)* , ***[vga_runinbackground_version](https://linux.die.net/man/3/vga_runinbackground_version)** (3)*

## Author

This manual page was edited by Michael Weller <[eowmob@exp-math.uni-essen.de](mailto:eowmob@exp-math.uni-essen.de)>. The exact source of the referenced function as well as of the original documentation is unknown.

It is very likely that both are at least to some extent are due to Harm Hanemaayer <[H.Hanemaayer@inter.nl.net](mailto:H.Hanemaayer@inter.nl.net)>.

Occasionally this might be wrong. I hereby asked to be excused by the original author and will happily accept any additions or corrections to this first version of the svgalib manual.

## Referenced By

**[vga_lockvc](https://linux.die.net/man/3/vga_lockvc)** (3), **[vga_unlockvc](https://linux.die.net/man/3/vga_unlockvc)** (3)