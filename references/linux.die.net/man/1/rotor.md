---
title: "rotor(1): screen saver - Linux man page"
source: "https://linux.die.net/man/1/rotor"
---

# rotor(1) - Linux man page

## Name

rotor - screen saver.

## Synopsis

**rotor** [-display *host:display.screen* ] [-visual *visual* ] [-window] [-root] [-count *number* ] [-cycles *number* ] [-delay *number* ] [-ncolors *number* ] [-size *number* ]

## Description

This draws a line segment moving along a complex spiraling curve.

## Options

**-visual *visual***
: Specify which visual to use. Legal values are the name of a visual class, or the id number (decimal or hex) of a specific visual.

**-window**
: Draw on a newly-created window. This is the default.

**-root**
: Draw on the root window.

**-count *number***
: Count. 0 - 20. Default: 4.

**-cycles *number***
: Length. 2 - 100. Default: 20.

**-delay *number***
: Per-frame delay, in microseconds. Default: 10000 (0.01 seconds.).

**-ncolors *number***
: Number of Colors. Default: 200.

**-size *number***
: Size. -50 - 50. Default: -6.

## Environment

**DISPLAY**
: to get the default host and display number.

**XENVIRONMENT**
: to get the name of a resource file that overrides the global resources stored in the RESOURCE_MANAGER property.

## See Also

***X** (1)* , ***[xscreensaver](https://linux.die.net/man/1/xscreensaver)** (1)*

## Copyright

Copyright © 2002 by Tom Lawrence. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided "as is" without express or implied warranty.

## Author

Tom Lawrence.