---
title: "juggle(1): juggling man screen saver - Linux man page"
source: "https://linux.die.net/man/1/juggle"
---

# juggle(1) - Linux man page

## Name

juggle - juggling man screen saver.

## Synopsis

**juggle** [-display *host:display.screen* ] [-visual *visual* ] [-window] [-root] [-count *number* ] [-trail *number* ] [-solid]

## Description

Draws a juggling stick-man.

## Options

**-visual *visual***
: Specify which visual to use. Legal values are the name of a visual class, or the id number (decimal or hex) of a specific visual.

**-window**
: Draw on a newly-created window. This is the default.

**-root**
: Draw on the root window.

**-count *number***
: Speed. 50 - 1000. Default: 150.

**-trail *number***
: Trail Length. 0 - 100. Default: 0.

**-solid | -no-solid**
: Whether to draw checkered balls.

## Environment

**DISPLAY**
: to get the default host and display number.

**XENVIRONMENT**
: to get the name of a resource file that overrides the global resources stored in the RESOURCE_MANAGER property.

## See Also

***X** (1)* , ***[xscreensaver](https://linux.die.net/man/1/xscreensaver)** (1)*

## Copyright

Copyright © 2002 by Tim Auckland. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided "as is" without express or implied warranty.

## Author

Tim Auckland.