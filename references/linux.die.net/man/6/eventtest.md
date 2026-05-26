---
title: eventtest(6) - Linux man page
source: "https://linux.die.net/man/6/eventtest"
---

# eventtest(6) - Linux man page

## Name

eventtest - test the waitevent function of svgalib

## Synopsis

**eventtest**

## Description

This is a kind of an upgraded ***[keytest](https://linux.die.net/man/6/keytest)** (6)* and ***[mousetest](https://linux.die.net/man/6/mousetest)** (6)* demo using the ***[vga_waitevent](https://linux.die.net/man/3/vga_waitevent)** (3)* function.

Use mouse to move cursor. **<1>** - **<9>** , **<0>** to set the cursor size. **<Space>** to change the cursor color. Left button to draw. Right button or **<Q>** to bailout.

The cursor goes on/off every half second by usage of a *timeout* passed to ***[vga_waitevent](https://linux.die.net/man/3/vga_waitevent)** (3)* . Every 5 seconds a string from a child process (the time) arrives asynchronously and is displayed by the frontend. This comes in through a ***[pipe](https://linux.die.net/man/2/pipe)** (2)* which is monitored by ***vga_waitevent** (2)* .

You can set a videomode to use by setting the environment variable **SVGALIB_DEFAULT_MODE** to a number (see vgatest for a list) or a string like G0x1x2 where you replace 0 with desired x resolution, 1 with the desired y rez, and 2 with the desired number of colors (2, 16, 256, 32K, 64K, 16M, 16M4). Again, only certain choices are available, see vgatest for a list.

In case nothing is selected, G320x200x256 is choosen.

This demo is part of svgalib and can be found in the *demos/* subdirectory of the original svgalib distribution. However, it is not installed in the system by default, s.t. it is unclear where you can find it if your svgalib was installed by some linux distribution. Even then, when you have the demo on your system, you probably won't have the sources s.t. it is only of limited use for you.

In case of any such problem, simply get an svgalib distribution from the net. You even don't need to install it. Just **make** in the *demos/* subdirecty. As of this writing, *svgalib-1.2.12.tar.gz* is the latest version and can be retrieved by ftp from *sunsite.unc.edu* at */pub/Linux/libs/graphics* and *tsx-11.mit.edu* at */pub/linux/sources/libs* which will most probably be mirrored by a site close to you.

## See Also

***[svgalib](https://linux.die.net/man/7/svgalib)** (7)* , ***[vgagl](https://linux.die.net/man/7/vgagl)** (7)* , ***[libvga.config](https://linux.die.net/man/5/libvga.config)** (5)* , ***[vga_waitevent](https://linux.die.net/man/3/vga_waitevent)** (3)* , ***[threed](https://linux.die.net/man/6/threed)** (6)* , ***[accel](https://linux.die.net/man/6/accel)** (6)* , ***[bg_test](https://linux.die.net/man/6/bg_test)** (6)* , ***[forktest](https://linux.die.net/man/6/forktest)** (6)* , ***[fun](https://linux.die.net/man/6/fun)** (6)* , ***[keytest](https://linux.die.net/man/6/keytest)** (6)* , ***[mousetest](https://linux.die.net/man/6/mousetest)** (6)* , ***[scrolltest](https://linux.die.net/man/6/scrolltest)** (6)* , ***[speedtest](https://linux.die.net/man/6/speedtest)** (6)* , ***[spin](https://linux.die.net/man/6/spin)** (6)* , ***[testaccel](https://linux.die.net/man/6/testaccel)** (6)* , ***[testgl](https://linux.die.net/man/6/testgl)** (6)* , ***[testlinear](https://linux.die.net/man/6/testlinear)** (6)* , ***[vgatest](https://linux.die.net/man/6/vgatest)** (6)* , ***[plane](https://linux.die.net/man/6/plane)** (6)* , ***[wrapdemo](https://linux.die.net/man/6/wrapdemo)** (6)*

## Author

This manual page was edited by Michael Weller <[eowmob@exp-math.uni-essen.de](mailto:eowmob@exp-math.uni-essen.de)>. The demos as well as the ***[vga_waitevent](https://linux.die.net/man/3/vga_waitevent)** (3)* function is due to him.

## Referenced By

**[joytest](https://linux.die.net/man/6/joytest)** (6), **[keyboard_clearstate](https://linux.die.net/man/3/keyboard_clearstate)** (3), **[keyboard_close](https://linux.die.net/man/3/keyboard_close)** (3), **[keyboard_getstate](https://linux.die.net/man/3/keyboard_getstate)** (3), **[keyboard_init_return_fd](https://linux.die.net/man/3/keyboard_init_return_fd)** (3), **[keyboard_keypressed](https://linux.die.net/man/3/keyboard_keypressed)** (3), **[keyboard_setdefaulteventhandler](https://linux.die.net/man/3/keyboard_setdefaulteventhandler)** (3), **[keyboard_translatekeys](https://linux.die.net/man/3/keyboard_translatekeys)** (3), **[keyboard_waitforupdate](https://linux.die.net/man/3/keyboard_waitforupdate)** (3), **[mjoytest](https://linux.die.net/man/6/mjoytest)** (6), **[mouse_close](https://linux.die.net/man/3/mouse_close)** (3), **[mouse_getposition_6d](https://linux.die.net/man/3/mouse_getposition_6d)** (3), **[mouse_getx](https://linux.die.net/man/3/mouse_getx)** (3), **[mouse_init](https://linux.die.net/man/3/mouse_init)** (3), **[mouse_seteventhandler](https://linux.die.net/man/3/mouse_seteventhandler)** (3), **[mouse_setposition](https://linux.die.net/man/3/mouse_setposition)** (3), **[mouse_setscale](https://linux.die.net/man/3/mouse_setscale)** (3), **[mouse_setwrap](https://linux.die.net/man/3/mouse_setwrap)** (3), **[mouse_setxrange](https://linux.die.net/man/3/mouse_setxrange)** (3), **[mouse_update](https://linux.die.net/man/3/mouse_update)** (3), **[mouse_waitforupdate](https://linux.die.net/man/3/mouse_waitforupdate)** (3), **[printftest](https://linux.die.net/man/6/printftest)** (6), **[vga_getkey](https://linux.die.net/man/3/vga_getkey)** (3), **[vga_setmousesupport](https://linux.die.net/man/3/vga_setmousesupport)** (3)