---
title: "providence(6): eye in glory screenhack - Linux man page"
source: "https://linux.die.net/man/6/providence"
---

# providence(6) - Linux man page

## Name

providence - eye in glory screenhack

## Synopsis

**providence** [-display *host:display.screen* ] [-window] [-root] [-install]  
[-visual *visual* ] [-delay *microseconds* ] [-wireframe] [-fps]

## Description

The *providence* code displays an eye, shrouded in glory, set upon the base of a pyramid.

## Options

*providence* accepts the following options:

**-window**
: Draw on a newly-created window. This is the default.

**-root**
: Draw on the root window.

**-install**
: Install a private colormap for the window.

**-eye**
: Draw an eye/$.

**-visual *visual***
: Specify which visual to use. Legal values are the name of a visual class, or the id number (decimal or hex) of a specific visual.

**-wireframe**
: Render in wireframe (with hidden line removal) instead of as textured solids.

**-fps**
: Display the current frame rate, CPU load, and polygon count.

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

Blair Tennessy <[tennessy@cs.ubc.ca](mailto:tennessy@cs.ubc.ca)>, 11-May-2004.