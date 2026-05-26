---
title: xgetwmprotocols(3) - Linux man page
source: "https://linux.die.net/man/3/xgetwmprotocols"
---

# xgetwmprotocols(3) - Linux man page

## Name

XSetWMProtocols, XGetWMProtocols - set or read a window's WM_PROTOCOLS property

## Syntax

Status XSetWMProtocols(Display * *display* , Window *w* , Atom * *protocols* , int *count* );

Status XGetWMProtocols(Display * *display* , Window *w* , Atom ** *protocols_return* , int * *count_return* );

## Arguments

*display*

Specifies the connection to the X server.

*count*

Specifies the number of protocols in the list.
*count_return*
: Returns the number of protocols in the list.

*protocols*

Specifies the list of protocols.
*protocols_return*
: Returns the list of protocols.

## Description

The *XSetWMProtocols* function replaces the WM_PROTOCOLS property on the specified window with the list of atoms specified by the protocols argument. If the property does not already exist, *XSetWMProtocols* sets the WM_PROTOCOLS property on the specified window to the list of atoms specified by the protocols argument. The property is stored with a type of ATOM and a format of 32. If it cannot intern the WM_PROTOCOLS atom, *XSetWMProtocols* returns a zero status. Otherwise, it returns a nonzero status.

*XSetWMProtocols* can generate *BadAlloc* and *BadWindow* errors.

The *XGetWMProtocols* function returns the list of atoms stored in the WM_PROTOCOLS property on the specified window. These atoms describe window manager protocols in which the owner of this window is willing to participate. If the property exists, is of type ATOM, is of format 32, and the atom WM_PROTOCOLS can be interned, *XGetWMProtocols* sets the protocols_return argument to a list of atoms, sets the count_return argument to the number of elements in the list, and returns a nonzero status. Otherwise, it sets neither of the return arguments and returns a zero status. To release the list of atoms, use *XFree* .

*XGetWMProtocols* can generate a *BadWindow* error.

## Properties

WM_PROTOCOLS

: List of atoms that identify the communications protocols between the client and window manager in which the client is willing to participate.

## Diagnostics

*BadAlloc*

The server failed to allocate the requested resource or server memory.

*BadWindow*

A value for a Window argument does not name a defined Window.

## See Also

**[xallocclasshint](https://linux.die.net/man/3/xallocclasshint)** (3), **[xallociconsize](https://linux.die.net/man/3/xallociconsize)** (3), **[xallocsizehints](https://linux.die.net/man/3/xallocsizehints)** (3), **[xallocwmhints](https://linux.die.net/man/3/xallocwmhints)** (3), **[xfree](https://linux.die.net/man/3/xfree)** (3), **[xsetcommand](https://linux.die.net/man/3/xsetcommand)** (3), **[xsettransientforhint](https://linux.die.net/man/3/xsettransientforhint)** (3), **[xsettextproperty](https://linux.die.net/man/3/xsettextproperty)** (3), **[xsetwmclientmachine](https://linux.die.net/man/3/xsetwmclientmachine)** (3), **[xsetwmcolormapwindows](https://linux.die.net/man/3/xsetwmcolormapwindows)** (3), **[xsetwmiconname](https://linux.die.net/man/3/xsetwmiconname)** (3), **[xsetwmname](https://linux.die.net/man/3/xsetwmname)** (3), **[xsetwmproperties](https://linux.die.net/man/3/xsetwmproperties)** (3), **[xstringlisttotextproperty](https://linux.die.net/man/3/xstringlisttotextproperty)** (3) *  
Xlib - C Language X Interface*