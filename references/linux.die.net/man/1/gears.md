---
title: gears(1) - Linux man page
source: "https://linux.die.net/man/1/gears"
---

# gears(1) - Linux man page

## Name

gears - draw interlocking gears, for xscreensaver.

## Synopsis

**gears** [-display *host:display.screen* ] [-visual *visual* ] [-window] [-root] [-delay *number* ] [-cycles *number* ] [-planetary] [-wireframe] [-fps]

## Description

This draws sets of turning, interlocking gears, rotating in three dimensions.

## Options

**-visual *visual***
: Specify which visual to use. Legal values are the name of a visual class, or the id number (decimal or hex) of a specific visual.

**-window**
: Draw on a newly-created window. This is the default.

**-root**
: Draw on the root window.

**-delay *number***
: Per-frame delay, in microseconds. Default: 20000 (0.02 seconds.).

**-cycles *number***
: Rotational Speed. 1 - 30. Default: 2.

**-planetary**
: Draw a planetary gear system, instead of three simple gears.

**-wireframe**
: Render in wireframe instead of solid.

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

Copyright © 2002 by Jamie Zawinski. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided "as is" without express or implied warranty.

## Author

By Danny Sung, Brian Paul, Ed Mackey, and Jamie Zawinski.