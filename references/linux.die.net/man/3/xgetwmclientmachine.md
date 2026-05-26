---
title: xgetwmclientmachine(3) - Linux man page
source: "https://linux.die.net/man/3/xgetwmclientmachine"
---

# xgetwmclientmachine(3) - Linux man page

## Name

XSetWMClientMachine, XGetWMClientMachine - set or read a window's WM_CLIENT_MACHINE property

## Syntax

void XSetWMClientMachine(Display * *display* , Window *w* , XTextProperty * *text_prop* );

Status XGetWMClientMachine(Display * *display* , Window *w* , XTextProperty * *text_prop_return* );

## Arguments

*display*

Specifies the connection to the X server.

*text_prop*

Specifies the *XTextProperty* structure to be used.
*text_prop_return*
: Returns the *XTextProperty* structure.

*w*

Specifies the window.

## Description

The *XSetWMClientMachine* convenience function calls *XSetTextProperty* to set the WM_CLIENT_MACHINE property.

The *XGetWMClientMachine* convenience function performs an *XGetTextProperty* on the WM_CLIENT_MACHINE property. It returns a nonzero status on success; otherwise, it returns a zero status.

## Properties

WM_CLIENT_MACHINE

: The string name of the machine on which the client application is running.

## See Also

**[xallocclasshint](https://linux.die.net/man/3/xallocclasshint)** (3), **[xallociconsize](https://linux.die.net/man/3/xallociconsize)** (3), **[xallocsizehints](https://linux.die.net/man/3/xallocsizehints)** (3), **[xallocwmhints](https://linux.die.net/man/3/xallocwmhints)** (3), **[xsetcommand](https://linux.die.net/man/3/xsetcommand)** (3), **[xsettransientforhint](https://linux.die.net/man/3/xsettransientforhint)** (3), **[xsettextproperty](https://linux.die.net/man/3/xsettextproperty)** (3), **[xsetwmcolormapwindows](https://linux.die.net/man/3/xsetwmcolormapwindows)** (3), **[xsetwmiconname](https://linux.die.net/man/3/xsetwmiconname)** (3), **[xsetwmname](https://linux.die.net/man/3/xsetwmname)** (3), **[xsetwmproperties](https://linux.die.net/man/3/xsetwmproperties)** (3), **[xsetwmprotocols](https://linux.die.net/man/3/xsetwmprotocols)** (3), **[xstringlisttotextproperty](https://linux.die.net/man/3/xstringlisttotextproperty)** (3) *  
Xlib - C Language X Interface*