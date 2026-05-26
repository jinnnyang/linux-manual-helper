---
title: "whirlwindwarp(6): crazy moving stars - Linux man page"
source: "https://linux.die.net/man/6/whirlwindwarp"
---

# whirlwindwarp(6) - Linux man page

## Name

whirlwindwarp - crazy moving stars

## Synopsis

**whirlwindwarp** [-display *host:display.screen* ] [-foreground *color* ] [-background *color* ] [-window] [-root] [-mono] [-install] [-visual *visual* ] [-points *integer* ] [-tails *integer* ] [-fps]

## Description

*whirlwindwarp* plots stars moving according to various forcefields (simple 2D equations).

## Warning!

This screensaver may be *dangerous* for your eyes. Please don't watch it for too long!

## Options

*whirlwindwarp* accepts the following options:

**-window**
: Draw on a newly-created window. This is the default.

**-root**
: Draw on the root window.

**-mono**
: If on a color display, pretend we're on a monochrome display.

**-install**
: Install a private colormap for the window.

**-visual *visual***
: Specify which visual to use. Legal values are the name of a visual class, or the id number (decimal or hex) of a specific visual.

**-points *integer***
: The number of stars plotted (default 400).

**-tails *integer***
: The length of the tail of each star (default 8).

**-fps**
: Display the current frame rate and CPU load.

## Environment

**DISPLAY**
: to get the default host and display number.

**XENVIRONMENT**
: to get the name of a resource file that overrides the global resources stored in the RESOURCE_MANAGER property.

## See Also

***X** (1)* , ***[xscreensaver](https://linux.die.net/man/1/xscreensaver)** (1)*

## Copyright

Copyright © Paul "Joey" Clark. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided "as is" without express or implied warranty.

## Author

Paul "Joey" Clark <[pclark@cs.bris.ac.uk](mailto:pclark@cs.bris.ac.uk)> 10-Oct-00