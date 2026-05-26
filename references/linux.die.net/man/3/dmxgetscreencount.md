---
title: dmxgetscreencount(3) - Linux man page
source: "https://linux.die.net/man/3/dmxgetscreencount"
---

# dmxgetscreencount(3) - Linux man page

## Name

DMXGetScreenCount - determine number of back-end screens

## Synopsis

**#include <X11/extensions/dmxext.h>**

```
Bool DMXGetScreenCount(Display *dpy,                       int *screen_count);
```

## Description

**DMXGetScreenCount()** returns the number of back-end screens that a ***[xdmx](https://linux.die.net/man/1/xdmx)** (1)* server controls. Since a DMX screen usually fills all of the available area on a back-end server, there is usually a one-to-one correspondence between DMX screens and backend servers. However, it is also possible for a DMX screen to cover only part of the available area on a back-end server, and for more than one DMX screens to occupy different parts of the visible area on the same back-end server.

A DMX screen may be managed as a regular X screen in the ***[xdmx](https://linux.die.net/man/1/xdmx)** (1)* server or may be joined with other DMX screens using Xinerama.

## Return Value

**DMXGetScreenCount()** sets *screen_count* and returns **True** unless there is a protocol error.

## Notes

If Xinerama is active, only one logical screen will be available to clients of the ***[xdmx](https://linux.die.net/man/1/xdmx)** (1)* server. However, this call will accurately reflect the number of composite back-end screens that the ***[xdmx](https://linux.die.net/man/1/xdmx)** (1)* server is using.

## See Also

***[dmxgetscreenattributes](https://linux.die.net/man/3/dmxgetscreenattributes)** (3)* , ***[dmxchangescreensattributes](https://linux.die.net/man/3/dmxchangescreensattributes)** (3)* , ***[dmx](https://linux.die.net/man/3/dmx)** (3)* , ***[xdmx](https://linux.die.net/man/1/xdmx)** (1)*

## Referenced By

**[dmxgetwindowattributes](https://linux.die.net/man/3/dmxgetwindowattributes)** (3)