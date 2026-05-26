---
title: wrapdemo(6) - Linux man page
source: "https://linux.die.net/man/6/wrapdemo"
---

# wrapdemo(6) - Linux man page

## Name

wrapdemo - demonstrates surface wrapping of pixmaps

## Synopsis

**wrapdemo**

## Description

Demonstrates surface wrapping of pixmaps by wrapping a picture or Susanna Rubens around a 3-dimensional ball.

The demo prompts your for a mode to be used and several details. Just follow the instructions on the screen and make your selections.

Once the program runs you can use the following keys:

**<Q>** and **<A>** , **<Z>** and **<X>** , **<O>** and **<P>**
: to rotate the plane around the space axes.

**<T>** and **<V>** , **<F>** and **<G>** , **<W>** and **<S>**
: to move up, down, north, south, east, west. (world view only)

<Space>
: to toggle rendering vs. wire frame.

**<W>** and **<S>**
: to scale in non-world view compilation -- see plane.h

**<1>** and **<2>**
: to change rotation increment.

**<3>** through **<9>**
: to change surface density.

**<R>**
: to change shading method.

**<C>**
: to quit the program.

**<I>**
: to reset the rotation to the startup values.

This demo is part of svgalib and can be found in the *threeDkit/* subdirectory of the original svgalib distribution. However, it is not installed in the system by default, s.t. it is unclear where you can find it if your svgalib was installed by some linux distribution. Even then, when you have the demo on your system, you probably won't have the sources s.t. it is only of limited use for you.

In case of any such problem, simply get an svgalib distribution from the net. You even don't need to install it. Just **make** in the *threeDkit/* subdirectory. As of this writing, *svgalib-1.2.12.tar.gz* is the latest version and can be retrieved by ftp from *sunsite.unc.edu* at */pub/Linux/libs/graphics* and *tsx-11.mit.edu* at */pub/linux/sources/libs* which will most probably be mirrored by a site close to you.

## See Also

***[svgalib](https://linux.die.net/man/7/svgalib)** (7)* , ***[vgagl](https://linux.die.net/man/7/vgagl)** (7)* , ***[libvga.config](https://linux.die.net/man/5/libvga.config)** (5)* , ***[triangle](https://linux.die.net/man/3/triangle)** (3)* , ***striangle** (3)* , ***wtriangle** (3)* , ***swtriangle** (3)* , ***trisetcolorlookup** (3)* , ***trigetcolorlookup** (3)* , ***trisetdrawpoint** (3)* , ***[threedkit](https://linux.die.net/man/7/threedkit)** (7)* , ***[vgatest](https://linux.die.net/man/6/vgatest)** (6)* , ***[threed](https://linux.die.net/man/6/threed)** (6)* , ***[accel](https://linux.die.net/man/6/accel)** (6)* , ***[bg_test](https://linux.die.net/man/6/bg_test)** (6)* , ***[eventtest](https://linux.die.net/man/6/eventtest)** (6)* , ***[forktest](https://linux.die.net/man/6/forktest)** (6)* , ***[fun](https://linux.die.net/man/6/fun)** (6)* , ***[keytest](https://linux.die.net/man/6/keytest)** (6)* , ***[mousetest](https://linux.die.net/man/6/mousetest)** (6)* , ***[scrolltest](https://linux.die.net/man/6/scrolltest)** (6)* , ***[speedtest](https://linux.die.net/man/6/speedtest)** (6)* , ***[spin](https://linux.die.net/man/6/spin)** (6)* , ***[testaccel](https://linux.die.net/man/6/testaccel)** (6)* , ***[testgl](https://linux.die.net/man/6/testgl)** (6)* , ***[testlinear](https://linux.die.net/man/6/testlinear)** (6)* , ***[plane](https://linux.die.net/man/6/plane)** (6)*

## Author

This manual page was edited by Michael Weller <[eowmob@exp-math.uni-essen.de](mailto:eowmob@exp-math.uni-essen.de)>. The demos, the initial documentation and the whole threedkit stuff was done by Paul Sheer <[psheer@icon.co.za](mailto:psheer@icon.co.za)>.

Paper mail:

> Paul Sheer  
> P O BOX 890507  
> Lyndhurst  
> Johannesburg 2106  
> South Africa

Donations (by check or postal order) will be appreciated and will encourage further development of this software. However this is strictly on a voluntary basis where this software falls under the GNU LIBRARY GENERAL PUBLIC LICENSE.

## Referenced By

**[gl_striangle](https://linux.die.net/man/3/gl_striangle)** (3), **[gl_swtriangle](https://linux.die.net/man/3/gl_swtriangle)** (3), **[gl_triangle](https://linux.die.net/man/3/gl_triangle)** (3), **[gl_trisetcolorlookup](https://linux.die.net/man/3/gl_trisetcolorlookup)** (3), **[gl_trisetdrawpoint](https://linux.die.net/man/3/gl_trisetdrawpoint)** (3), **[gl_wtriangle](https://linux.die.net/man/3/gl_wtriangle)** (3), **[joytest](https://linux.die.net/man/6/joytest)** (6), **[mjoytest](https://linux.die.net/man/6/mjoytest)** (6), **[printftest](https://linux.die.net/man/6/printftest)** (6)