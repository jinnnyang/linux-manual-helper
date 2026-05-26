---
title: xgetxcbconnection(3) - Linux man page
source: "https://linux.die.net/man/3/xgetxcbconnection"
---

# xgetxcbconnection(3) - Linux man page

## Name

XGetXCBConnection - get the XCB connection for an Xlib Display

## Syntax

#include <X11/Xlib-xcb.h>

xcb_connection_t *XGetXCBConnection(Display * *dpy* );

## Arguments

*dpy*

Specifies the connection to the X server.

## Description

The *XGetXCBConnection* function returns the XCB connection associated with an Xlib Display. Clients can use this XCB connection with functions from the XCB library, just as they would with an XCB connection created with XCB. Callers of this function must link to libX11-xcb and a version of Xlib built with XCB support.

## See Also

**[xopendisplay](https://linux.die.net/man/3/xopendisplay)** (3), **[xseteventqueueowner](https://linux.die.net/man/3/xseteventqueueowner)** (3), *  
Xlib - C Language X Interface*