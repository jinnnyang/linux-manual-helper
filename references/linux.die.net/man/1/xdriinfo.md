---
title: "xdriinfo(1): query config info of DRI drivers - Linux man page"
source: "https://linux.die.net/man/1/xdriinfo"
---

# xdriinfo(1) - Linux man page

## Name

xdriinfo - query configuration information of DRI drivers

## Synopsis

**xdriinfo** [-display *displayname* ] [command]

## Description

*xdriinfo* can be used to query configuration information of direct rendering drivers. If no command argument is specified it lists the names of the direct rendering drivers for all screens.

Valid commands are:

**nscreens**
: Print the number of screens.

**driver *screen***
: Print the name of the direct rendering driver for *screen* .

**options *screen|driver***
: Print the XML document describing the configuration options of a driver. The driver can be specified directly by *driver* name or indirectly by *screen* number. If the driver name is specified directly then no X connection is needed.

## Environment

**DISPLAY**
: The default display.

## See Also

***[x](https://linux.die.net/man/7/x)** (7)* , ***[xdpyinfo](https://linux.die.net/man/1/xdpyinfo)** (1)* , ***[xwininfo](https://linux.die.net/man/1/xwininfo)** (1)* , ***[xvinfo](https://linux.die.net/man/1/xvinfo)** (1)* , ***[glxinfo](https://linux.die.net/man/1/glxinfo)** (1)* , ***[xprop](https://linux.die.net/man/1/xprop)** (1)*

## Author

Felix Kuehling