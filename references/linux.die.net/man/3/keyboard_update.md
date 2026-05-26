---
title: "keyboard_update(3): process raw keyboard events - Linux man page"
source: "https://linux.die.net/man/3/keyboard_update"
---

# keyboard_update(3) - Linux man page

## Name

keyboard_update, keyboard_waitforupdate - process raw keyboard events

## Synopsis

**#include <vgakeyboard.h>**

**int keyboard_update(void);**  
**void keyboard_waitforupdate(void);**

## Description

These routines check the keyboard buffer for any raw keyboard events and do the necessary updates to the internal buffers of ***[keyboard_clearstate](https://linux.die.net/man/3/keyboard_clearstate)** (3)* and ***[keyboard_keypressed](https://linux.die.net/man/3/keyboard_keypressed)** (3)* .

When there are no such events, **keyboard_update()** returns 0 immediately (non-zero else) whereas **keyboard_waitforupdate()** blocks and waits until an event occurs.

***[vga_waitevent](https://linux.die.net/man/3/vga_waitevent)** (3)* allows to wait for keyboard and other events at the same time.

## See Also

***[svgalib](https://linux.die.net/man/7/svgalib)** (7)* , ***[vgagl](https://linux.die.net/man/7/vgagl)** (7)* , ***[libvga.config](https://linux.die.net/man/5/libvga.config)** (5)* , ***[keytest](https://linux.die.net/man/6/keytest)** (6)* , ***[eventtest](https://linux.die.net/man/6/eventtest)** (6)* , ***[keyboard_seteventhandler](https://linux.die.net/man/3/keyboard_seteventhandler)** (3)* , ***[keyboard_init](https://linux.die.net/man/3/keyboard_init)** (3)* , ***[keyboard_init_return_fd](https://linux.die.net/man/3/keyboard_init_return_fd)** (3)* , ***[keyboard_close](https://linux.die.net/man/3/keyboard_close)** (3)* , ***[keyboard_setdefaulteventhandler](https://linux.die.net/man/3/keyboard_setdefaulteventhandler)** (3)* , ***[keyboard_getstate](https://linux.die.net/man/3/keyboard_getstate)** (3)* , ***[keyboard_clearstate](https://linux.die.net/man/3/keyboard_clearstate)** (3)* , ***[keyboard_translatekeys](https://linux.die.net/man/3/keyboard_translatekeys)** (3)* , ***[keyboard_keypressed](https://linux.die.net/man/3/keyboard_keypressed)** (3)* , ***[vga_waitevent](https://linux.die.net/man/3/vga_waitevent)** (3)*

## Author

This manual page was edited by Michael Weller <[eowmob@exp-math.uni-essen.de](mailto:eowmob@exp-math.uni-essen.de)>. The exact source of the referenced function as well as of the original documentation is unknown.

It is very likely that both are at least to some extent are due to Harm Hanemaayer <[H.Hanemaayer@inter.nl.net](mailto:H.Hanemaayer@inter.nl.net)>.

Occasionally this might be wrong. I hereby asked to be excused by the original author and will happily accept any additions or corrections to this first version of the svgalib manual.