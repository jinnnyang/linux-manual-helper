---
title: "vermiculate(1): to move in worm-like manner - Linux man page"
source: "https://linux.die.net/man/1/vermiculate"
---

# vermiculate(1) - Linux man page

## Name

vermiculate - to move in a worm-like manner.

## Synopsis

**vermiculate** [-display *host:display.screen* ] [-visual *visual* ] [-window] [-root]

## Description

Draws squiggly worm-like paths.

## Options

**-visual *visual***
: Specify which visual to use. Legal values are the name of a visual class, or the id number (decimal or hex) of a specific visual.

**-window**
: Draw on a newly-created window. This is the default.

**-root**
: Draw on the root window.

## Environment

**DISPLAY**
: to get the default host and display number.

**XENVIRONMENT**
: to get the name of a resource file that overrides the global resources stored in the RESOURCE_MANAGER property.

## See Also

***X** (1)* , ***[xscreensaver](https://linux.die.net/man/1/xscreensaver)** (1)*

## Copyright

Copyright © 2002 by Tyler Pierce. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided "as is" without express or implied warranty.

## Author

Tyler Pierce.