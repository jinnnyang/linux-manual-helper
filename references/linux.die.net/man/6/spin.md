---
title: spin(6) - Linux man page
source: "https://linux.die.net/man/6/spin"
---

# spin(6) - Linux man page

## Name

spin - test a 6-dimension mouse or pointer device with svgalib

## Synopsis

**spin**

## Description

Another mouse test program. This is the first svgalib program to use the 6-dimensional mouse routines. It draws a wireframe spheroid on the screen which can be moved left/right, up/down, in/out, or rotated along the x, y, or z axes.

**Button bindings are:**

**A** - Decrease Sensitivity (Right Mouse Button)
**B** - Change color (Middle Mouse Button)
**C** - Increase Sensitivity (Left Mouse Button)
**D** - Increase Number of Sides
**E** - Decrease Number of Sides
**F** - Quit ( **<Ctrl>-C** )
If you only have a two dimensional mouse with three or fewer buttons you will only be able to move the mouse in two dimensions (left/right and in/out) and will not be able to move up/down or spin the spheroid. Note: the initial mouse sensitivity is optimised for the Spacetec series of controllers, which are much more sensitive than the usual mouse. Increasing the sensitivity is advised for users of other types of devices.

The demo works always in mode 320x200x256. It prompts your for an integer, the number of sides the sphere has (the higher the smoother looks the spere).

This demo is part of svgalib and can be found in the *demos/* subdirectory of the original svgalib distribution. However, it is not installed in the system by default, s.t. it is unclear where you can find it if your svgalib was installed by some linux distribution. Even then, when you have the demo on your system, you probably won't have the sources s.t. it is only of limited use for you.

In case of any such problem, simply get an svgalib distribution from the net. You even don't need to install it. Just **make** in the *demos/* subdirecty. As of this writing, *svgalib-1.2.12.tar.gz* is the latest version and can be retrieved by ftp from *sunsite.unc.edu* at */pub/Linux/libs/graphics* and *tsx-11.mit.edu* at */pub/linux/sources/libs* which will most probably be mirrored by a site close to you.

## See Also

**[svgalib](https://linux.die.net/man/7/svgalib)** (7), **[vgagl](https://linux.die.net/man/7/vgagl)** (7), **[libvga.config](https://linux.die.net/man/5/libvga.config)** (5), **[mouse_setposition_6d](https://linux.die.net/man/3/mouse_setposition_6d)** (3), **[threed](https://linux.die.net/man/6/threed)** (6), **[accel](https://linux.die.net/man/6/accel)** (6), **[bg_test](https://linux.die.net/man/6/bg_test)** (6), **[eventtest](https://linux.die.net/man/6/eventtest)** (6), **[forktest](https://linux.die.net/man/6/forktest)** (6), **[fun](https://linux.die.net/man/6/fun)** (6), **[keytest](https://linux.die.net/man/6/keytest)** (6), **[mousetest](https://linux.die.net/man/6/mousetest)** (6), **[scrolltest](https://linux.die.net/man/6/scrolltest)** (6), **[speedtest](https://linux.die.net/man/6/speedtest)** (6), **[testaccel](https://linux.die.net/man/6/testaccel)** (6), **[testgl](https://linux.die.net/man/6/testgl)** (6), **[testlinear](https://linux.die.net/man/6/testlinear)** (6), **[vgatest](https://linux.die.net/man/6/vgatest)** (6), **[plane](https://linux.die.net/man/6/plane)** (6), **[wrapdemo](https://linux.die.net/man/6/wrapdemo)** (6)

## Author

This manual page was edited by Michael Weller <[eowmob@exp-math.uni-essen.de](mailto:eowmob@exp-math.uni-essen.de)>. The exact source of the referenced demo as well as of the original documentation is unknown.

It is very likely that both are at least to some extent are due to Harm Hanemaayer <[H.Hanemaayer@inter.nl.net](mailto:H.Hanemaayer@inter.nl.net)>.

Occasionally this might be wrong. I hereby asked to be excused by the original author and will happily accept any additions or corrections to this first version of the svgalib manual.

## Referenced By

**[joytest](https://linux.die.net/man/6/joytest)** (6), **[mjoytest](https://linux.die.net/man/6/mjoytest)** (6), **[mouse_getcaps](https://linux.die.net/man/3/mouse_getcaps)** (3), **[printftest](https://linux.die.net/man/6/printftest)** (6), **[vga_getmonitortype](https://linux.die.net/man/3/vga_getmonitortype)** (3), **[vga_getmousetype](https://linux.die.net/man/3/vga_getmousetype)** (3)