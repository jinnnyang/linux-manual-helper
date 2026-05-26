---
title: moebius(1) - Linux man page
source: "https://linux.die.net/man/1/moebius"
---

# moebius(1) - Linux man page

## Name

moebius - Escher's Moebuis Strip II, with ants.

## Synopsis

**moebius** [-display *host:display.screen* ] [-visual *visual* ] [-window] [-root] [-delay *number* ] [-solidmoebius] [-wireframe] [-noants] [-fps]

## Description

Another M. C. Escher hack by Marcelo Vianna, this one draws ''Moebius Strip II,'' a GL image of ants walking along the surface of a moebius strip.

## Options

**-visual *visual***
: Specify which visual to use. Legal values are the name of a visual class, or the id number (decimal or hex) of a specific visual.

**-window**
: Draw on a newly-created window. This is the default.

**-root**
: Draw on the root window.

**-delay *number***
: Per-frame delay, in microseconds. Default: 20000 (0.02 seconds.).

**-solidmoebius**
: Solid Floor.

**-wireframe**
: Render in wireframe instead of solid.

**-noants | -no-noants**
: Draw Ants. Boolean.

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

Copyright © 2002 by Marcelo Vianna. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided "as is" without express or implied warranty.

## Author

Marcelo Vianna.