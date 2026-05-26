---
title: xsetwmcolormapwindows(3) - Linux man page
source: "https://linux.die.net/man/3/xsetwmcolormapwindows"
---

# xsetwmcolormapwindows(3) - Linux man page

## Name

XSetWMColormapWindows, XGetWMColormapWindows - set or read a window's WM_COLORMAP_WINDOWS property

## Syntax

Status XSetWMColormapWindows(Display * *display* , Window *w* , Window * *colormap_windows* , int *count* );

Status XGetWMColormapWindows(Display * *display* , Window *w* , Window ** *colormap_windows_return* , int * *count_return* );

## Arguments

*display*

Specifies the connection to the X server.
*colormap_windows*
: Specifies the list of windows.

*colormap_windows_return*
: Returns the list of windows.

*count*

Specifies the number of windows in the list.
*count_return*
: Returns the number of windows in the list.

*w*

Specifies the window.

## Description

The *XSetWMColormapWindows* function replaces the WM_COLORMAP_WINDOWS property on the specified window with the list of windows specified by the colormap_windows argument. It the property does not already exist, *XSetWMColormapWindows* sets the WM_COLORMAP_WINDOWS property on the specified window to the list of windows specified by the colormap_windows argument. The property is stored with a type of WINDOW and a format of 32. If it cannot intern the WM_COLORMAP_WINDOWS atom, *XSetWMColormapWindows* returns a zero status. Otherwise, it returns a nonzero status.

*XSetWMColormapWindows* can generate *BadAlloc* and *BadWindow* errors.

The *XGetWMColormapWindows* function returns the list of window identifiers stored in the WM_COLORMAP_WINDOWS property on the specified window. These identifiers indicate the colormaps that the window manager may need to install for this window. If the property exists, is of type WINDOW, is of format 32, and the atom WM_COLORMAP_WINDOWS can be interned, *XGetWMColormapWindows* sets the windows_return argument to a list of window identifiers, sets the count_return argument to the number of elements in the list, and returns a nonzero status. Otherwise, it sets neither of the return arguments and returns a zero status. To release the list of window identifiers, use *XFree* .

*XGetWMColormapWindows* can generate a *BadWindow* error.

## Properties

WM_COLORMAP_WINDOWS

: The list of window IDs that may need a different colormap from that of their top-level window.

## Diagnostics

*BadAlloc*

The server failed to allocate the requested resource or server memory.

*BadWindow*

A value for a Window argument does not name a defined Window.

## See Also

**[xallocclasshint](https://linux.die.net/man/3/xallocclasshint)** (3), **[xallociconsize](https://linux.die.net/man/3/xallociconsize)** (3), **[xallocsizehints](https://linux.die.net/man/3/xallocsizehints)** (3), **[xallocwmhints](https://linux.die.net/man/3/xallocwmhints)** (3), **[xfree](https://linux.die.net/man/3/xfree)** (3), **[xsetcommand](https://linux.die.net/man/3/xsetcommand)** (3), **[xsettransientforhint](https://linux.die.net/man/3/xsettransientforhint)** (3), **[xsettextproperty](https://linux.die.net/man/3/xsettextproperty)** (3), **[xsetwmclientmachine](https://linux.die.net/man/3/xsetwmclientmachine)** (3), **[xsetwmiconname](https://linux.die.net/man/3/xsetwmiconname)** (3), **[xsetwmname](https://linux.die.net/man/3/xsetwmname)** (3), **[xsetwmproperties](https://linux.die.net/man/3/xsetwmproperties)** (3), **[xsetwmprotocols](https://linux.die.net/man/3/xsetwmprotocols)** (3), **[xstringlisttotextproperty](https://linux.die.net/man/3/xstringlisttotextproperty)** (3) *  
Xlib - C Language X Interface*