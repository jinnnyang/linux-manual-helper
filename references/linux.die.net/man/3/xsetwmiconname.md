---
title: xsetwmiconname(3) - Linux man page
source: "https://linux.die.net/man/3/xsetwmiconname"
---

# xsetwmiconname(3) - Linux man page

## Name

XSetWMIconName, XGetWMIconName, XSetIconName, XGetIconName - set or read a window's WM_ICON_NAME property

## Syntax

void XSetWMIconName(Display * *display* , Window *w* , XTextProperty * *text_prop* );

Status XGetWMIconName(Display * *display* , Window *w* , XTextProperty * *text_prop_return* );
int XSetIconName(Display * *display* , Window *w* , char * *icon_name* );
Status XGetIconName(Display * *display* , Window *w* , char ** *icon_name_return* );

## Arguments

*display*

Specifies the connection to the X server.

*icon_name*

Specifies the icon name, which should be a null-terminated string.
*icon_name_return*
: Returns the window's icon name, which is a null-terminated string.

*text_prop*

Specifies the *XTextProperty* structure to be used.
*text_prop_return*
: Returns the *XTextProperty* structure.

*w*

Specifies the window.

## Description

The *XSetWMIconName* convenience function calls *XSetTextProperty* to set the WM_ICON_NAME property.

The *XGetWMIconName* convenience function calls *XGetTextProperty* to obtain the WM_ICON_NAME property. It returns a nonzero status on success; otherwise, it returns a zero status.

The *XSetIconName* function sets the name to be displayed in a window's icon.

*XSetIconName* can generate *BadAlloc* and *BadWindow* errors.

The *XGetIconName* function returns the name to be displayed in the specified window's icon. If it succeeds, it returns a nonzero status; otherwise, if no icon name has been set for the window, it returns zero. If you never assigned a name to the window, *XGetIconName* sets icon_name_return to NULL. If the data returned by the server is in the Latin Portable Character Encoding, then the returned string is in the Host Portable Character Encoding. Otherwise, the result is implementation-dependent. When finished with it, a client must free the icon name string using *XFree* .

*XGetIconName* can generate a *BadWindow* error.

## Properties

WM_ICON_NAME

: The name to be used in an icon.

## Diagnostics

*BadAlloc*

The server failed to allocate the requested resource or server memory.

*BadWindow*

A value for a Window argument does not name a defined Window.

## See Also

**[xallocclasshint](https://linux.die.net/man/3/xallocclasshint)** (3), **[xallociconsize](https://linux.die.net/man/3/xallociconsize)** (3), **[xallocsizehints](https://linux.die.net/man/3/xallocsizehints)** (3), **[xallocwmhints](https://linux.die.net/man/3/xallocwmhints)** (3), **[xfree](https://linux.die.net/man/3/xfree)** (3), **[xsetcommand](https://linux.die.net/man/3/xsetcommand)** (3), **[xsettransientforhint](https://linux.die.net/man/3/xsettransientforhint)** (3), **[xsettextproperty](https://linux.die.net/man/3/xsettextproperty)** (3), **[xsetwmclientmachine](https://linux.die.net/man/3/xsetwmclientmachine)** (3), **[xsetwmcolormapwindows](https://linux.die.net/man/3/xsetwmcolormapwindows)** (3), **[xsetwmname](https://linux.die.net/man/3/xsetwmname)** (3), **[xsetwmproperties](https://linux.die.net/man/3/xsetwmproperties)** (3), **[xsetwmprotocols](https://linux.die.net/man/3/xsetwmprotocols)** (3), **[xstringlisttotextproperty](https://linux.die.net/man/3/xstringlisttotextproperty)** (3) *  
Xlib - C Language X Interface*