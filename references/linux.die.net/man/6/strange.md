---
title: "strange(6): draws strange attractors - Linux man page"
source: "https://linux.die.net/man/6/strange"
---

# strange(6) - Linux man page

## Name

strange - draws strange attractors

## Synopsis

**strange** [-display *host:display.screen* ] [-foreground *color* ] [-background *color* ] [-window] [-root] [-mono] [-install] [-visual *visual* ] [-ncolors *integer* ] [-delay *microseconds* ]

[-fps]

## Description

The *strange* program draws strange attractors

## Options

*strange* accepts the following options:

**-window**
: Draw on a newly-created window. This is the default.

**-root**
: Draw on the root window.

**-mono**
: If on a color display, pretend we're on a monochrome display.

**-install**
: Install a private colormap for the window.

**-visual *visual***
: Specify which visual to use. Legal values are the name of a visual class, or the id number (decimal or hex) of a specific visual.

**-ncolors *integer***
: How many colors should be used (if possible). Default 100. The colors are chosen randomly.

**-fps**
: Display the current frame rate and CPU load.

## Environment

**DISPLAY**
: to get the default host and display number.

**XENVIRONMENT**
: to get the name of a resource file that overrides the global resources stored in the RESOURCE_MANAGER property.

## See Also

***X** (1)* , ***[xscreensaver](https://linux.die.net/man/1/xscreensaver)** (1)* , ***[xlock](https://linux.die.net/man/1/xlock)** (1)*

## Copyright

Copyright © 1997 by Massimino Pascal.

Permission to use, copy, modify, and distribute this software and its documentation for any purpose and without fee is hereby granted, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation.

## Author

Massimino Pascal <[Pascal.Massimon@ens.fr](mailto:Pascal.Massimon@ens.fr)>, 1997.

Ability to run standalone or with *xscreensaver* added by Jamie Zawinski <[jwz@jwz.org](mailto:jwz@jwz.org)>, 10-May-97.