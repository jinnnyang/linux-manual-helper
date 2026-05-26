---
title: "compass(6): draws spinning compass - Linux man page"
source: "https://linux.die.net/man/6/compass"
---

# compass(6) - Linux man page

## Name

compass - draws a spinning compass.

## Synopsis

**compass** [-display *host:display.screen* ] [-visual *visual* ] [-window] [-root] [-delay *number* ] [-no-db] [-fps]

## Description

This draws a compass, with all elements spinning about randomly, for that ''lost and nauseous'' feeling.

## Options

**-visual *visual***
: Specify which visual to use. Legal values are the name of a visual class, or the id number (decimal or hex) of a specific visual.

**-window**
: Draw on a newly-created window. This is the default.

**-root**
: Draw on the root window.

**-delay *number***
: Per-frame delay, in microseconds. Default: 20000 (0.02 seconds.).

**-db | -no-db**
: Double Buffer. Boolean.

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

Copyright © 2002 by Jamie Zawinski. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided "as is" without express or implied warranty.

## Author

Jamie Zawinski.