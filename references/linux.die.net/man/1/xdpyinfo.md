---
title: "xdpyinfo(1): info utility for X - Linux man page"
source: "https://linux.die.net/man/1/xdpyinfo"
---

# xdpyinfo(1) - Linux man page

## Name

xdpyinfo - display information utility for X

## Synopsis

**xdpyinfo** [-display *displayname* ] [-queryExtensions] [-ext *extension-name* ]

## Description

*Xdpyinfo* is a utility for displaying information about an X server. It is used to examine the capabilities of a server, the predefined values for various parameters used in communicating between clients and the server, and the different types of screens and visuals that are available.

By default, numeric information (opcode, base event, base error) about protocol extensions is not displayed. This information can be obtained with the **-queryExtensions** option. Use of this option on servers that dynamically load extensions will likely cause all possible extensions to be loaded, which can be slow and can consume significant server resources.

Detailed information about a particular extension is displayed with the **-ext** *extensionName* option. If *extensionName* is **all** , information about all extensions supported by both *xdpyinfo* and the server is displayed.

## Environment

**DISPLAY**
: To get the default host, display number, and screen.

## See Also

***[x](https://linux.die.net/man/7/x)** (7)* , ***[xprop](https://linux.die.net/man/1/xprop)** (1)* , ***[xrdb](https://linux.die.net/man/1/xrdb)** (1)* , ***[xwininfo](https://linux.die.net/man/1/xwininfo)** (1)* , ***[xdriinfo](https://linux.die.net/man/1/xdriinfo)** (1)* , ***[xvinfo](https://linux.die.net/man/1/xvinfo)** (1)* , ***[glxinfo](https://linux.die.net/man/1/glxinfo)** (1)*

## Author

Jim Fulton, MIT X Consortium  
Support for the XFree86-VidModeExtension, XFree86-DGA, XFree86-Misc, and XKB extensions added by Joe Moss

## Referenced By

**[dpsinfo](https://linux.die.net/man/1/dpsinfo)** (1), **[dstat](https://linux.die.net/man/1/dstat)** (1), **[webcollage](https://linux.die.net/man/6/webcollage)** (6), **[x11vnc](https://linux.die.net/man/1/x11vnc)** (1), **[xev](https://linux.die.net/man/1/xev)** (1), **[xnest](https://linux.die.net/man/1/xnest)** (1), **[xscreensaver](https://linux.die.net/man/1/xscreensaver)** (1), **[xscreensaver-gl-helper](https://linux.die.net/man/1/xscreensaver-gl-helper)** (1)