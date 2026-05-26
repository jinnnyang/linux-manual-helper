---
title: "deco(1): draw tacky 70s basement wall panelling - Linux man page"
source: "https://linux.die.net/man/1/deco"
---

# deco(1) - Linux man page

## Name

deco - draw tacky 70s basement wall panelling

## Synopsis

**deco** [-display *host:display.screen* ] [-foreground *color* ] [-background *color* ] [-window] [-root] [-mono] [-install] [-visual *visual* ] [-delay *seconds* ] [-max-depth *int* ] [-min-width *int* ] [-min-height *int* ] [-cycle] [-no-cycle] [-cycle-delay]

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=& The *deco* program subdivides and colors rectangles randomly. It looks kind of like Brady-Bunch-era rec-room wall paneling. (Raven says: "this screensaver is ugly enough to peel paint.")

## Options

*deco* accepts the following options:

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

**-delay *seconds***
: How long to wait before starting over. Default 5 seconds.

**-max-depth *integer***
: How deep to subdivide. Default 12. Default 8.

**-min-width *integer***
: **-min-height *integer*** The size of the smallest rectangle to draw. Default 20x20.

**-cycle**
**-no-cycle**
: Whether to do color cycling. Default False.

**-cycle-delay *usecs***
: If color cycling, how often to change the colors. Default 1000000, or 1 second.

## Environment

**DISPLAY**
: to get the default host and display number.

**XENVIRONMENT**
: to get the name of a resource file that overrides the global resources stored in the RESOURCE_MANAGER property.

## See Also

***X** (1)* , ***[xscreensaver](https://linux.die.net/man/1/xscreensaver)** (1)*

## Copyright

Copyright © 1997 by Jamie Zawinski. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided "as is" without express or implied warranty.

## Author

Jamie Zawinski <[jwz@jwz.org](mailto:jwz@jwz.org)>, 26-Apr-97, based on code by Michael D. Bayne <[mdb@go2net.com](mailto:mdb@go2net.com)>.