---
title: mouse_setxrange(3) - Linux man page
source: "https://linux.die.net/man/3/mouse_setxrange"
---

# mouse_setxrange(3) - Linux man page

## Name

mouse_setxrange, mouse_setyrange - define the boundaries for the mouse cursor

## Synopsis

**#include <vgamouse.h>**

**void mouse_setxrange(int** *x1* **, int** *x2* **);**  
**void mouse_setyrange(int** *y1* **, int** *y2* **);**

## Description

These two define the boundaries for mouse cursor. *x1* , *x2* , *y1* , and *y2* are the coordinates of the left, right, bottom, and top edges of the screen, respectively.

The return values of ***[mouse_getx](https://linux.die.net/man/3/mouse_getx)** (3)* and ***[mouse_gety](https://linux.die.net/man/3/mouse_gety)** (3)* will always stay in these boundaries.

For 3d pointer devices, there is actually another interface. See ***[mouse_getposition_6d](https://linux.die.net/man/3/mouse_getposition_6d)** (3)* .

## See Also

***[svgalib](https://linux.die.net/man/7/svgalib)** (7)* , ***[vgagl](https://linux.die.net/man/7/vgagl)** (7)* , ***[libvga.config](https://linux.die.net/man/5/libvga.config)** (5)* , ***[eventtest](https://linux.die.net/man/6/eventtest)** (6)* , ***[mouse_close](https://linux.die.net/man/3/mouse_close)** (3)* , ***[mouse_init](https://linux.die.net/man/3/mouse_init)** (3)* , ***[mouse_getposition_6d](https://linux.die.net/man/3/mouse_getposition_6d)** (3)* , ***[mouse_setposition](https://linux.die.net/man/3/mouse_setposition)** (3)* , ***[mouse_setscale](https://linux.die.net/man/3/mouse_setscale)** (3)* , ***[mouse_setwrap](https://linux.die.net/man/3/mouse_setwrap)** (3)* , ***[mouse_getx](https://linux.die.net/man/3/mouse_getx)** (3)* , ***[mouse_update](https://linux.die.net/man/3/mouse_update)** (3)* , ***[mouse_waitforupdate](https://linux.die.net/man/3/mouse_waitforupdate)** (3)* , ***[vga_setmousesupport](https://linux.die.net/man/3/vga_setmousesupport)** (3)* , ***[mouse_seteventhandler](https://linux.die.net/man/3/mouse_seteventhandler)** (3)* , ***[vga_waitevent](https://linux.die.net/man/3/vga_waitevent)** (3)*

## Author

This manual page was edited by Michael Weller <[eowmob@exp-math.uni-essen.de](mailto:eowmob@exp-math.uni-essen.de)>. The exact source of the referenced function as well as of the original documentation is unknown.

It is very likely that both are at least to some extent are due to Harm Hanemaayer <[H.Hanemaayer@inter.nl.net](mailto:H.Hanemaayer@inter.nl.net)>.

Occasionally this might be wrong. I hereby asked to be excused by the original author and will happily accept any additions or corrections to this first version of the svgalib manual.

## Referenced By

**[mouse_getcaps](https://linux.die.net/man/3/mouse_getcaps)** (3), **[vga_getmousetype](https://linux.die.net/man/3/vga_getmousetype)** (3)