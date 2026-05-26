---
title: "bg_test(6): test background mode of svgalib - Linux man page"
source: "https://linux.die.net/man/6/bg_test"
---

# bg_test(6) - Linux man page

## Name

bg_test - test the background mode of svgalib

## Synopsis

**bg_test [** *linear* **]**

## Description

Tests the enhanced support of recent svgalibs to draw while switched to the background. Draws a small centered white box then waits until you switch to another vc. Draws some outer box frame around it **while** background, which you can see when you switch back to it. For obvious reasons, your version of svgalib must have **BACKGROUND** support enabled (which is the default as of this writing). When finished, press any key to end **bg_test** .

The demo uses a **G320x200x256** mode or the one you set with **SVGALIB_DEFAULT_MODE** .

If you specify the *linear* parameter the demo will use ***[vgagl](https://linux.die.net/man/7/vgagl)** (7)* and ***[vga_setlinearaddressing](https://linux.die.net/man/3/vga_setlinearaddressing)** (3)* to test linear mode in background.

This demo is part of svgalib and can be found in the *demos/* subdirectory of the original svgalib distribution. However, it is not installed in the system by default, s.t. it is unclear where you can find it if your svgalib was installed by some linux distribution. Even then, when you have the demo on your system, you probably won't have the sources s.t. it is only of limited use for you.

In case of any such problem, simply get an svgalib distribution from the net. You even don't need to install it. Just **make** in the *demos/* subdirecty. As of this writing, *svgalib-1.2.12.tar.gz* is the latest version and can be retrieved by ftp from *sunsite.unc.edu* at */pub/Linux/libs/graphics* and *tsx-11.mit.edu* at */pub/linux/sources/libs* which will most probably be mirrored by a site close to you.

## See Also

***[svgalib](https://linux.die.net/man/7/svgalib)** (7)* , ***[vgagl](https://linux.die.net/man/7/vgagl)** (7)* , ***[libvga.config](https://linux.die.net/man/5/libvga.config)** (5)* , ***[vga_runinbackground](https://linux.die.net/man/3/vga_runinbackground)** (3)* , ***[threed](https://linux.die.net/man/6/threed)** (6)* , ***[accel](https://linux.die.net/man/6/accel)** (6)* , ***[eventtest](https://linux.die.net/man/6/eventtest)** (6)* , ***[forktest](https://linux.die.net/man/6/forktest)** (6)* , ***[fun](https://linux.die.net/man/6/fun)** (6)* , ***[keytest](https://linux.die.net/man/6/keytest)** (6)* , ***[mousetest](https://linux.die.net/man/6/mousetest)** (6)* , ***[scrolltest](https://linux.die.net/man/6/scrolltest)** (6)* , ***[speedtest](https://linux.die.net/man/6/speedtest)** (6)* , ***[spin](https://linux.die.net/man/6/spin)** (6)* , ***[testaccel](https://linux.die.net/man/6/testaccel)** (6)* , ***[testgl](https://linux.die.net/man/6/testgl)** (6)* , ***[testlinear](https://linux.die.net/man/6/testlinear)** (6)* , ***[vgatest](https://linux.die.net/man/6/vgatest)** (6)* , ***[plane](https://linux.die.net/man/6/plane)** (6)* , ***[wrapdemo](https://linux.die.net/man/6/wrapdemo)** (6)*

## Author

This manual page was edited by Michael Weller <[eowmob@exp-math.uni-essen.de](mailto:eowmob@exp-math.uni-essen.de)>. The exact source of the referenced demo as well as of the original documentation is unknown.

It is very likely that both are at least to some extent are due to Harm Hanemaayer <[H.Hanemaayer@inter.nl.net](mailto:H.Hanemaayer@inter.nl.net)>.

Occasionally this might be wrong. I hereby asked to be excused by the original author and will happily accept any additions or corrections to this first version of the svgalib manual.

## Referenced By

**[joytest](https://linux.die.net/man/6/joytest)** (6), **[mjoytest](https://linux.die.net/man/6/mjoytest)** (6), **[printftest](https://linux.die.net/man/6/printftest)** (6), **[vga_lockvc](https://linux.die.net/man/3/vga_lockvc)** (3), **[vga_oktowrite](https://linux.die.net/man/3/vga_oktowrite)** (3), **[vga_runinbackground_version](https://linux.die.net/man/3/vga_runinbackground_version)** (3), **[vga_unlockvc](https://linux.die.net/man/3/vga_unlockvc)** (3)