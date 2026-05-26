---
title: "xundefinecursor(3): define cursors - Linux man page"
source: "https://linux.die.net/man/3/xundefinecursor"
---

# xundefinecursor(3) - Linux man page

## Name

XDefineCursor, XUndefineCursor - define cursors

## Syntax

int XDefineCursor(Display * *display* , Window *w* , Cursor *cursor* );

int XUndefineCursor(Display * *display* , Window *w* );

## Arguments

*cursor*

Specifies the cursor that is to be displayed or *None* .

*display*

Specifies the connection to the X server.

*w*

Specifies the window.

## Description

If a cursor is set, it will be used when the pointer is in the window. If the cursor is *None* , it is equivalent to *XUndefineCursor* .

*XDefineCursor* can generate *BadCursor* and *BadWindow* errors.

The *XUndefineCursor* function undoes the effect of a previous *XDefineCursor* for this window. When the pointer is in the window, the parent's cursor will now be used. On the root window, the default cursor is restored.

*XUndefineCursor* can generate a *BadWindow* error.

## Diagnostics

*BadAlloc*

The server failed to allocate the requested resource or server memory.

*BadCursor*

A value for a Cursor argument does not name a defined Cursor.

*BadWindow*

A value for a Window argument does not name a defined Window.

## See Also

**[xcreatefontcursor](https://linux.die.net/man/3/xcreatefontcursor)** (3), **[xrecolorcursor](https://linux.die.net/man/3/xrecolorcursor)** (3) *  
Xlib - C Language X Interface*