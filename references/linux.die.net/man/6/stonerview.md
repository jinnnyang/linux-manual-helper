---
title: "stonerview(6): 3D undulating ribbons of squares - Linux man page"
source: "https://linux.die.net/man/6/stonerview"
---

# stonerview(6) - Linux man page

## Name

stonerview - 3D undulating ribbons of squares.

## Synopsis

**stonerview** [-display *host:display.screen* ] [-visual *visual* ] [-window] [-root] [-wireframe] [-fps]

## Description

Chains of colorful squares dance around each other in complex spiral patterns. This is a clone of the SGI "electropaint" screen saver.

## Options

**-visual *visual***
: Specify which visual to use. Legal values are the name of a visual class, or the id number (decimal or hex) of a specific visual.

**-window**
: Draw on a newly-created window. This is the default.

**-root**
: Draw on the root window.

**-wireframe**
: Render in wireframe instead of solid.

**-fps**
: Display the current frame rate, CPU load, and polygon count.

## Environment

**DISPLAY**
: to get the default host and display number.

**XENVIRONMENT**
: to get the name of a resource file that overrides the global resources stored in the RESOURCE_MANAGER property.

## See Also

***X** (1)* , ***[xscreensaver](https://linux.die.net/man/1/xscreensaver)** (1)*

## Copyright

Copyright © 2002 by Andrew Plotkin. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided "as is" without express or implied warranty.

## Author

Andrew Plotkin.