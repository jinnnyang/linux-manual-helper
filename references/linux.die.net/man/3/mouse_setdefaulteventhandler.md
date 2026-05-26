---
title: mouse_setdefaulteventhandler(3) - Linux man page
source: "https://linux.die.net/man/3/mouse_setdefaulteventhandler"
---

# mouse_setdefaulteventhandler(3) - Linux man page

## Name

mouse_seteventhandler, mouse_setdefaulteventhandler - set a mouse event handler

## Synopsis

**#include <vgamouse.h>**

**typedef void (*** *__mouse_handler* **) (int** *button* **, int** *dx* **, int** *dy* **, int** *dz* **, int** *drx* **, int** *dry* **, int** *drz* **);** /* is already in **#include <vgamouse.h>** included */

**void mouse_seteventhandler(__mouse_handler** *handler* **);**  
**void mouse_setdefaulteventhandler(void);**

## Description

***[mouse_update](https://linux.die.net/man/3/mouse_update)** (3)* and ***[mouse_waitforupdate](https://linux.die.net/man/3/mouse_waitforupdate)** (3)* will call this function for each change of mouse state and you can do your own book keeping and maybe even draw a mouse cursor.

**mouse_setdefaulteventhandler()** activates the default handler.

## See Also

***[svgalib](https://linux.die.net/man/7/svgalib)** (7)* , ***[vgagl](https://linux.die.net/man/7/vgagl)** (7)* , ***[libvga.config](https://linux.die.net/man/5/libvga.config)** (5)* , ***[eventtest](https://linux.die.net/man/6/eventtest)** (6)* , ***[mouse_close](https://linux.die.net/man/3/mouse_close)** (3)* , ***[mouse_init](https://linux.die.net/man/3/mouse_init)** (3)* , ***[mouse_getposition_6d](https://linux.die.net/man/3/mouse_getposition_6d)** (3)* , ***[mouse_setposition](https://linux.die.net/man/3/mouse_setposition)** (3)* , ***[mouse_setscale](https://linux.die.net/man/3/mouse_setscale)** (3)* , ***[mouse_setwrap](https://linux.die.net/man/3/mouse_setwrap)** (3)* , ***[mouse_setxrange](https://linux.die.net/man/3/mouse_setxrange)** (3)* , ***[mouse_getx](https://linux.die.net/man/3/mouse_getx)** (3)* , ***[mouse_update](https://linux.die.net/man/3/mouse_update)** (3)* , ***[mouse_waitforupdate](https://linux.die.net/man/3/mouse_waitforupdate)** (3)* , ***[vga_setmousesupport](https://linux.die.net/man/3/vga_setmousesupport)** (3)* , ***[vga_waitevent](https://linux.die.net/man/3/vga_waitevent)** (3)*

## Author

This manual page was edited by Michael Weller <[eowmob@exp-math.uni-essen.de](mailto:eowmob@exp-math.uni-essen.de)>. The exact source of the referenced function as well as of the original documentation is unknown.

It is very likely that both are at least to some extent are due to Harm Hanemaayer <[H.Hanemaayer@inter.nl.net](mailto:H.Hanemaayer@inter.nl.net)>.

Occasionally this might be wrong. I hereby asked to be excused by the original author and will happily accept any additions or corrections to this first version of the svgalib manual.