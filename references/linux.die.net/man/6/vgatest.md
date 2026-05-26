---
title: vgatest(6) - Linux man page
source: "https://linux.die.net/man/6/vgatest"
---

# vgatest(6) - Linux man page

## Name

vgatest - makes basic tests on any svgalib graphics mode

## Synopsis

**vgatest**

## Description

Mode test program. First the program gives a list of the supported modes, then you enter a number and **vgatest** displays a test pattern in that mode.

The test pattern consists of a sequence of crosses (in different colors, if the mode support has different colors) in the top left corner.

Below you see either four horizontal color bars (white, red, green, and blue with increasing intensity from left to right) or vertical stripes.

If the mode has 32K or more colors, six squares will appear on top of that, each showing some different smooth color shades

The whole pattern is enclosed in a white border around the edge of the screen.

See below for details of the test pattern in case you need to verify that it is being displayed correctly or diagnose a problem with the display.

It also shows some details from ***[vga_getmodeinfo](https://linux.die.net/man/3/vga_getmodeinfo)** (3)* .

To terminate the display and exit the program, hit any key. If that key is 'd', **vgatest** dumps the values of all the SVGA registers to Standard Output, in the manner of vga_dumpregs() before exiting.

This demo is part of svgalib and can be found in the *demos/* subdirectory of the original svgalib distribution. However, it is not installed in the system by default, s.t. it is unclear where you can find it if your svgalib was installed by some linux distribution. Even then, when you have the demo on your system, you probably won't have the sources s.t. it is only of limited use for you.

In case of any such problem, simply get an svgalib distribution from the net. You even don't need to install it. Just **make** in the *demos/* subdirecty. As of this writing, *svgalib-1.2.12.tar.gz* is the latest version and can be retrieved by ftp from *sunsite.unc.edu* at */pub/Linux/libs/graphics* and *tsx-11.mit.edu* at */pub/linux/sources/libs* which will most probably be mirrored by a site close to you.

### The Test Pattern

Here are the details of the test pattern that **vgatest** displays.

The screen is surrounded by a white frame which is at the very edges of the screen and one pixel thick.

At the top of the screen is a set of 16 overlapping crosses, lined up horizontally 5 pixels apart. Each cross is composed of a one pixel thick line sloping down at 45 degrees and one sloping up at 45 degrees meeting in the center. The top of each of these lines is at the 11th raster line on the screen and the bottom is at the 90th, so the crosses are 80 lines high. The leftmost pixel of the crosses is in the 11th column of the screen and the rightmost is in the 165th column. The lines are in multiple colors, but each line is one color (except where it intersects another line).

Below the crosses are either 4 horizontal bands of color or vertical bars. If the mode has 2 or 16 colors, you get the vertical bars. If the mode has 256, 32K, 64K, or 16M colors, you get the horizontal bands of color.

For a 2 color mode, the vertical bars are are one pixel wide white bars, spaced 4 pixels apart all the way across the screen on a black background. The first white bar is in the 3rd column. (But don't forget the white border described above).

For a 16 color mode, the vertical bars are one pixel wide and contiguous, filling the 3rd column from the left through the 3rd column from the right. The bars cycle through each of the 16 colors from left to right.

The vertical bars start in the 101st raster line and end in the 3rd line from the bottom of the screen.

For a higher color mode, the color bands fill the 3rd column from the left through the 3rd column from the right. (leaving a column of black and the aforementioned white border at the edges). The bands are all the same height with nothing between them. They are as large as will fit starting in the 101st line of the screen and ending at or before the 3rd line from the bottom. So depending on the number of lines on the screen, there are 1, 2, 3, or 4 black lines between the lowest bar and the white bottom border.

The hues of the bands are, from top to bottom, white, red, green, and blue. Each band goes from zero to maximal brightness from left to right.

In addition to the color bands, for a mode with 32K or more colors, six squares, 64 pixels on a side are arranged in a matrix centered on the screen, spaced 32 pixels apart. They replace any other part of the test pattern. These are actual squares only if your monitor displays square pixels in this mode, i.e. 64 columns is the same length as 64 lines. Normal monitors, properly adjusted, display square pixels for 1024 x 768 modes, but may not for other geometries.

Each square contains 4096 different colors, one pixel per color, in smooth transition. In each top square, one color component (red, green, or blue) is zero another varies linearly in the vertical direction and the other varies linearly in the Y direction. The bottom squares are the same except that one color component is maximum instead of zero.

## See Also

***[svgalib](https://linux.die.net/man/7/svgalib)** (7)* , ***[vgagl](https://linux.die.net/man/7/vgagl)** (7)* , ***[libvga.config](https://linux.die.net/man/5/libvga.config)** (5)* , ***[vga_getmodeinfo](https://linux.die.net/man/3/vga_getmodeinfo)** (3)* , ***[threed](https://linux.die.net/man/6/threed)** (6)* , ***[accel](https://linux.die.net/man/6/accel)** (6)* , ***[bg_test](https://linux.die.net/man/6/bg_test)** (6)* , ***[eventtest](https://linux.die.net/man/6/eventtest)** (6)* , ***[forktest](https://linux.die.net/man/6/forktest)** (6)* , ***[fun](https://linux.die.net/man/6/fun)** (6)* , ***[keytest](https://linux.die.net/man/6/keytest)** (6)* , ***[mousetest](https://linux.die.net/man/6/mousetest)** (6)* , ***[scrolltest](https://linux.die.net/man/6/scrolltest)** (6)* , ***[speedtest](https://linux.die.net/man/6/speedtest)** (6)* , ***[spin](https://linux.die.net/man/6/spin)** (6)* , ***[testaccel](https://linux.die.net/man/6/testaccel)** (6)* , ***[testgl](https://linux.die.net/man/6/testgl)** (6)* , ***[testlinear](https://linux.die.net/man/6/testlinear)** (6)* , ***[plane](https://linux.die.net/man/6/plane)** (6)* , ***[wrapdemo](https://linux.die.net/man/6/wrapdemo)** (6)*

## Author

This manual page was edited by Michael Weller <[eowmob@exp-math.uni-essen.de](mailto:eowmob@exp-math.uni-essen.de)>. The exact source of the referenced demo as well as of the original documentation is unknown.

It is very likely that both are at least to some extent are due to Harm Hanemaayer <[H.Hanemaayer@inter.nl.net](mailto:H.Hanemaayer@inter.nl.net)>.

Occasionally this might be wrong. I hereby asked to be excused by the original author and will happily accept any additions or corrections to this first version of the svgalib manual.

## Referenced By

**[joytest](https://linux.die.net/man/6/joytest)** (6), **[mjoytest](https://linux.die.net/man/6/mjoytest)** (6), **[printftest](https://linux.die.net/man/6/printftest)** (6), **[svgalib.et4000](https://linux.die.net/man/7/svgalib.et4000)** (7), **[svgalib.mach32](https://linux.die.net/man/7/svgalib.mach32)** (7), **[vga_getcurrentchipset](https://linux.die.net/man/3/vga_getcurrentchipset)** (3), **[vga_getcurrentmode](https://linux.die.net/man/3/vga_getcurrentmode)** (3), **[vga_getdefaultmode](https://linux.die.net/man/3/vga_getdefaultmode)** (3), **[vga_getgraphmem](https://linux.die.net/man/3/vga_getgraphmem)** (3), **[vga_getmodename](https://linux.die.net/man/3/vga_getmodename)** (3), **[vga_getmodenumber](https://linux.die.net/man/3/vga_getmodenumber)** (3), **[vga_getpalette](https://linux.die.net/man/3/vga_getpalette)** (3), **[vga_getpalvec](https://linux.die.net/man/3/vga_getpalvec)** (3), **[vga_hasmode](https://linux.die.net/man/3/vga_hasmode)** (3), **[vga_lastmodenumber](https://linux.die.net/man/3/vga_lastmodenumber)** (3), **[vga_setchipset](https://linux.die.net/man/3/vga_setchipset)** (3), **[vga_setchipsetandfeatures](https://linux.die.net/man/3/vga_setchipsetandfeatures)** (3), **[vga_setcolor](https://linux.die.net/man/3/vga_setcolor)** (3), **[vga_setegacolor](https://linux.die.net/man/3/vga_setegacolor)** (3), **[vga_setmode](https://linux.die.net/man/3/vga_setmode)** (3), **[vga_setmodex](https://linux.die.net/man/3/vga_setmodex)** (3), **[vga_setpage](https://linux.die.net/man/3/vga_setpage)** (3), **[vga_setpalette](https://linux.die.net/man/3/vga_setpalette)** (3), **[vga_setpalvec](https://linux.die.net/man/3/vga_setpalvec)** (3), **[vga_setreadpage](https://linux.die.net/man/3/vga_setreadpage)** (3), **[vga_setrgbcolor](https://linux.die.net/man/3/vga_setrgbcolor)** (3), **[vga_setwritepage](https://linux.die.net/man/3/vga_setwritepage)** (3)