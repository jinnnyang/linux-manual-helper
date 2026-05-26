---
title: keyboard_close(3) - Linux man page
source: "https://linux.die.net/man/3/keyboard_close"
---

# keyboard_close(3) - Linux man page

## Name

keyboard_close - return the keyboard to normal operation from raw mode

## Synopsis

**#include <vgakeyboard.h>**

**void keyboard_close(void);**

## Description

This routine returns the keyboard to normal operation from raw mode. If you used one of the **keyboard_init_*()** routines you should call it prior to leaving

your svgalib application as a keyboard in raw mode

## See Also

***[svgalib](https://linux.die.net/man/7/svgalib)** (7)* , ***[vgagl](https://linux.die.net/man/7/vgagl)** (7)* , ***[libvga.config](https://linux.die.net/man/5/libvga.config)** (5)* , ***[keytest](https://linux.die.net/man/6/keytest)** (6)* , ***[eventtest](https://linux.die.net/man/6/eventtest)** (6)* , ***[keyboard_seteventhandler](https://linux.die.net/man/3/keyboard_seteventhandler)** (3)* , ***[keyboard_init](https://linux.die.net/man/3/keyboard_init)** (3)* , ***[keyboard_init_return_fd](https://linux.die.net/man/3/keyboard_init_return_fd)** (3)* , ***[keyboard_update](https://linux.die.net/man/3/keyboard_update)** (3)* , ***[keyboard_waitforupdate](https://linux.die.net/man/3/keyboard_waitforupdate)** (3)* , ***[keyboard_setdefaulteventhandler](https://linux.die.net/man/3/keyboard_setdefaulteventhandler)** (3)* , ***[keyboard_getstate](https://linux.die.net/man/3/keyboard_getstate)** (3)* , ***[keyboard_clearstate](https://linux.die.net/man/3/keyboard_clearstate)** (3)* , ***[keyboard_translatekeys](https://linux.die.net/man/3/keyboard_translatekeys)** (3)* , ***[keyboard_keypressed](https://linux.die.net/man/3/keyboard_keypressed)** (3)* , ***[vga_waitevent](https://linux.die.net/man/3/vga_waitevent)** (3)*

## Author

This manual page was edited by Michael Weller <[eowmob@exp-math.uni-essen.de](mailto:eowmob@exp-math.uni-essen.de)>. The exact source of the referenced function as well as of the original documentation is unknown.

It is very likely that both are at least to some extent are due to Harm Hanemaayer <[H.Hanemaayer@inter.nl.net](mailto:H.Hanemaayer@inter.nl.net)>.

Occasionally this might be wrong. I hereby asked to be excused by the original author and will happily accept any additions or corrections to this first version of the svgalib manual.

## Referenced By

**[vga_getkey](https://linux.die.net/man/3/vga_getkey)** (3)