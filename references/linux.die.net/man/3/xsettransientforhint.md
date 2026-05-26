---
title: xsettransientforhint(3) - Linux man page
source: "https://linux.die.net/man/3/xsettransientforhint"
---

# xsettransientforhint(3) - Linux man page

## Name

XSetTransientForHint, XGetTransientForHint - set or read a window's WM_TRANSIENT_FOR property

## Syntax

int XSetTransientForHint(Display * *display* , Window *w* , Window *prop_window* );

Status XGetTransientForHint(Display * *display* , Window *w* , Window * *prop_window_return* );

## Arguments

*display*

Specifies the connection to the X server.

*w*

Specifies the window.
*prop_window*
: Specifies the window that the WM_TRANSIENT_FOR property is to be set to.

*prop_window_return*
: Returns the WM_TRANSIENT_FOR property of the specified window.

## Description

The *XSetTransientForHint* function sets the WM_TRANSIENT_FOR property of the specified window to the specified prop_window.

*XSetTransientForHint* can generate *BadAlloc* and *BadWindow* errors.

The *XGetTransientForHint* function returns the WM_TRANSIENT_FOR property for the specified window. It returns a nonzero status on success; otherwise, it returns a zero status.

*XGetTransientForHint* can generate a *BadWindow* error.

## Properties

WM_TRANSIENT_FOR

: Set by application programs to indicate to the window manager that a transient top-level window, such as a dialog box.

## Diagnostics

*BadAlloc*

The server failed to allocate the requested resource or server memory.

*BadWindow*

A value for a Window argument does not name a defined Window.

## See Also

**[xallocclasshint](https://linux.die.net/man/3/xallocclasshint)** (3), **[xallociconsize](https://linux.die.net/man/3/xallociconsize)** (3), **[xallocsizehints](https://linux.die.net/man/3/xallocsizehints)** (3), **[xallocwmhints](https://linux.die.net/man/3/xallocwmhints)** (3), **[xsetcommand](https://linux.die.net/man/3/xsetcommand)** (3), **[xsettextproperty](https://linux.die.net/man/3/xsettextproperty)** (3), **[xsetwmclientmachine](https://linux.die.net/man/3/xsetwmclientmachine)** (3), **[xsetwmcolormapwindows](https://linux.die.net/man/3/xsetwmcolormapwindows)** (3), **[xsetwmiconname](https://linux.die.net/man/3/xsetwmiconname)** (3), **[xsetwmname](https://linux.die.net/man/3/xsetwmname)** (3), **[xsetwmproperties](https://linux.die.net/man/3/xsetwmproperties)** (3), **[xsetwmprotocols](https://linux.die.net/man/3/xsetwmprotocols)** (3), **[xstringlisttotextproperty](https://linux.die.net/man/3/xstringlisttotextproperty)** (3) *  
Xlib - C Language X Interface*