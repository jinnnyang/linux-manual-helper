---
title: "antinspect(1): ant model inspection screenhack - Linux man page"
source: "https://linux.die.net/man/1/antinspect"
---

# antinspect(1) - Linux man page

## Name

antinspect - ant model inspection screenhack

## Synopsis

**antinspect** [-display *host:display.screen* ] [-window] [-root] [-install] [-visual *visual* ] [-delay *microseconds* ] [-fps]

## Description

The *antinspect* code displays three ant-powered balls churning in a circle.

## Options

*antinspect* accepts the following options:

**-window**
: Draw on a newly-created window. This is the default.

**-root**
: Draw on the root window.

**-install**
: Install a private colormap for the window.

**-shadows**
: Draw shadows on ground

**-visual *visual***
: Specify which visual to use. Legal values are the name of a visual class, or the id number (decimal or hex) of a specific visual. **-fps** Display a running tally of how many frames per second are being rendered. In conjunction with **-delay 0** , this can be a useful benchmark of your GL performance.

## Environment

**DISPLAY**
: to get the default host and display number.

**XENVIRONMENT**
: to get the name of a resource file that overrides the global resources stored in the RESOURCE_MANAGER property.

## See Also

***X** (1)* , ***[xscreensaver](https://linux.die.net/man/1/xscreensaver)** (1) **[xscreensaver-demo](https://linux.die.net/man/1/xscreensaver-demo)** (1)* , ***[xscreensaver-getimage](https://linux.die.net/man/1/xscreensaver-getimage)** (1)*

## Copyright

Copyright © 2004 by Blair Tennessy. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided "as is" without express or implied warranty.

## Author

Blair Tennessy <[tennessy@cs.ubc.ca](mailto:tennessy@cs.ubc.ca)>, 15-March-2004.