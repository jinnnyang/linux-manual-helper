---
title: flipflop(1) - Linux man page
source: "https://linux.die.net/man/1/flipflop"
---

# flipflop(1) - Linux man page

## Name

flipflop - draws a grid of 3D squares that change positions

## Synopsis

**flipflop** [-display *host:display.screen* ] [-visual *visual* ] [-window] [-root] [-delay *number* ] [-holdtime *number* ] [-changetime *number* ] [-no-texture] [-no-fog] [-wireframe] [-fps]

## Description

Flipflop draws a grid of 3D colored tiles that change positions with each other.

## Options

**-visual *visual***
: Specify which visual to use. Legal values are the name of a visual class, or the id number (decimal or hex) of a specific visual.

**-window**
: Draw on a newly-created window. This is the default.

**-root**
: Draw on the root window.

**-delay *number***
: Per-frame delay, in microseconds. Default: 20000 (0.02 seconds.).

**-wireframe**
: Only draw outlines.

**-fps | -no-fps**
: Whether to show a frames-per-second display at the bottom of the screen.

## Environment

**DISPLAY**
: to get the default host and display number.

**XENVIRONMENT**
: to get the name of a resource file that overrides the global resources stored in the RESOURCE_MANAGER property.

## See Also

***X** (1)* , ***[xscreensaver](https://linux.die.net/man/1/xscreensaver)** (1)*

## Copyright

Copyright © 2003 by Kevin Ogden. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided "as is" without express or implied warranty.

## Author

Kevin Ogden <[kogden1@hotmail.com](mailto:kogden1@hotmail.com)>