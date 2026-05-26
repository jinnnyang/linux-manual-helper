---
title: xsetcommand(3) - Linux man page
source: "https://linux.die.net/man/3/xsetcommand"
---

# xsetcommand(3) - Linux man page

## Name

XSetCommand, XGetCommand - set or read a window's WM_COMMAND property

## Syntax

int XSetCommand(Display * *display* , Window *w* , char ** *argv* , int *argc* );

Status XGetCommand(Display * *display* , Window *w* , char *** *argv_return* , int * *argc_return* );

## Arguments

*argc*

Specifies the number of arguments.
*argc_return*
: Returns the number of arguments returned.

*argv*

Specifies the application's argument list.
*argv_return*
: Returns the application's argument list.

*display*

Specifies the connection to the X server.

*w*

Specifies the window.

## Description

The *XSetCommand* function sets the command and arguments used to invoke the application. (Typically, argv is the argv array of your main program.) If the strings are not in the Host Portable Character Encoding, the result is implementation-dependent.

*XSetCommand* can generate *BadAlloc* and *BadWindow* errors.

The *XGetCommand* function reads the WM_COMMAND property from the specified window and returns a string list. If the WM_COMMAND property exists, it is of type STRING and format 8. If sufficient memory can be allocated to contain the string list, *XGetCommand* fills in the argv_return and argc_return arguments and returns a nonzero status. Otherwise, or if any other error is encountered, it returns a zero status. If the data returned by the server is in the Latin Portable Character Encoding, then the returned strings are in the Host Portable Character Encoding. Otherwise, the result is implementation-dependent. To free the memory allocated to the string list, use *XFreeStringList* .

## Properties

WM_COMMAND

: The command and arguments, null-separated, used to invoke the application.

## Diagnostics

*BadAlloc*

The server failed to allocate the requested resource or server memory.

*BadWindow*

A value for a Window argument does not name a defined Window.

## See Also

**[xallocclasshint](https://linux.die.net/man/3/xallocclasshint)** (3), **[xallociconsize](https://linux.die.net/man/3/xallociconsize)** (3), **[xallocsizehints](https://linux.die.net/man/3/xallocsizehints)** (3), **[xallocwmhints](https://linux.die.net/man/3/xallocwmhints)** (3), **[xsettransientforhint](https://linux.die.net/man/3/xsettransientforhint)** (3), **[xsettextproperty](https://linux.die.net/man/3/xsettextproperty)** (3), **[xsetwmclientmachine](https://linux.die.net/man/3/xsetwmclientmachine)** (3), **[xsetwmcolormapwindows](https://linux.die.net/man/3/xsetwmcolormapwindows)** (3), **[xsetwmiconname](https://linux.die.net/man/3/xsetwmiconname)** (3), **[xsetwmname](https://linux.die.net/man/3/xsetwmname)** (3), **[xsetwmproperties](https://linux.die.net/man/3/xsetwmproperties)** (3), **[xsetwmprotocols](https://linux.die.net/man/3/xsetwmprotocols)** (3), **[xstringlisttotextproperty](https://linux.die.net/man/3/xstringlisttotextproperty)** (3) *  
Xlib - C Language X Interface*