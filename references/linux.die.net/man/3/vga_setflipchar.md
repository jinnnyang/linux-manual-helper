---
title: "vga_setflipchar(3): set char causing vga_flip() - Linux man page"
source: "https://linux.die.net/man/3/vga_setflipchar"
---

# vga_setflipchar(3) - Linux man page

## Name

vga_setflipchar - set the character causing a vga_flip()

## Synopsis

**#include <vga.h>**

**int vga_setflipchar(int** *c* **);**

## Description

This sets the ASCII code of the key which causes ***[vga_getch](https://linux.die.net/man/3/vga_getch)** (3)* to shortly switch between graphics and text mode when waiting for a keypress. **<ESC>** is the default at startup.

Because one can now swicth directly between consoles even when in graphics modes and the use of ***[vga_flip](https://linux.die.net/man/3/vga_flip)** (3)* is discouraged except for debugging, this function is just there for vgalib compatibility but has no effect!

## See Also

***[svgalib](https://linux.die.net/man/7/svgalib)** (7)* , ***[vgagl](https://linux.die.net/man/7/vgagl)** (7)* , ***[libvga.config](https://linux.die.net/man/5/libvga.config)** (5)* , ***[vga_flip](https://linux.die.net/man/3/vga_flip)** (3)* , ***[vga_getkey](https://linux.die.net/man/3/vga_getkey)** (3)* , ***[vga_waitevent](https://linux.die.net/man/3/vga_waitevent)** (3)* ,

## Author

This manual page was edited by Michael Weller <[eowmob@exp-math.uni-essen.de](mailto:eowmob@exp-math.uni-essen.de)>. The exact source of the referenced function as well as of the original documentation is unknown.

It is very likely that both are at least to some extent are due to Harm Hanemaayer <[H.Hanemaayer@inter.nl.net](mailto:H.Hanemaayer@inter.nl.net)>.

Occasionally this might be wrong. I hereby asked to be excused by the original author and will happily accept any additions or corrections to this first version of the svgalib manual.