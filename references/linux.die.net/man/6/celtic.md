---
title: "celtic(6): draws celtic cross-stich patterns - Linux man page"
source: "https://linux.die.net/man/6/celtic"
---

# celtic(6) - Linux man page

## Name

celtic - draws celtic cross-stich patterns

## Synopsis

**ifs** [-display *host:display.screen* ] [-visual *visual* ] [-window] [-root] [-delay *number* ] [-delay2 *number* ] [-ncolors *number* ] [-graph *mode* ] [-fps]

## Description

The *celtic* program repeatedly draws random cross-stitch patterns.

## Options

**-visual *visual***
: Specify which visual to use. Legal values are the name of a visual class, or the id number (decimal or hex) of a specific visual.

**-window**
: Draw on a newly-created window. This is the default.

**-root**
: Draw on the root window.

**-delay *number***
: Per-frame delay, in microseconds. Default: 10000.

**-delay2 *number***
: Delay between patterns, in seconds. Default: 5.

**-ncolors *number***
: Number of colours to use. Default: 20.

**-graph**
: Whether to render the underlying graph. Default: no.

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

Copyright © 2005 by Max Froumentin. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided "as is" without express or implied warranty.

## Author

Max Froumentin <[max@lapin-bleu.net](mailto:max@lapin-bleu.net)>