---
title: "vga_getch(3): wait for key - Linux man page"
source: "https://linux.die.net/man/3/vga_getch"
---

# vga_getch(3) - Linux man page

## Name

vga_getch - wait for a key

## Synopsis

**#include <vga.h>**

**int vga_getch(void);**

## Description

waits for a key press just like ***[getchar](https://linux.die.net/man/3/getchar)** (3)* would.

For a non blocking check for a keypress use ***[vga_getkey](https://linux.die.net/man/3/vga_getkey)** (3)* or use ***[vga_waitevent](https://linux.die.net/man/3/vga_waitevent)** (3)* if you want to wait for several events to occur at once.

## See Also

***[svgalib](https://linux.die.net/man/7/svgalib)** (7)* , ***[vgagl](https://linux.die.net/man/7/vgagl)** (7)* , ***[libvga.config](https://linux.die.net/man/5/libvga.config)** (5)* , ***[vga_getkey](https://linux.die.net/man/3/vga_getkey)** (3)* , ***[vga_setflipchar](https://linux.die.net/man/3/vga_setflipchar)** (3)* , ***[vga_waitevent](https://linux.die.net/man/3/vga_waitevent)** (3)* , ***[getchar](https://linux.die.net/man/3/getchar)** (3)*

## Author

This manual page was edited by Michael Weller <[eowmob@exp-math.uni-essen.de](mailto:eowmob@exp-math.uni-essen.de)>. The exact source of the referenced function as well as of the original documentation is unknown.

It is very likely that both are at least to some extent are due to Harm Hanemaayer <[H.Hanemaayer@inter.nl.net](mailto:H.Hanemaayer@inter.nl.net)>.

Occasionally this might be wrong. I hereby asked to be excused by the original author and will happily accept any additions or corrections to this first version of the svgalib manual.

## Referenced By

**[keyboard_init_return_fd](https://linux.die.net/man/3/keyboard_init_return_fd)** (3)