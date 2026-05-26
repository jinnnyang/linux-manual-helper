---
title: xtgetkeyboardfocuswidget(3) - Linux man page
source: "https://linux.die.net/man/3/xtgetkeyboardfocuswidget"
---

# xtgetkeyboardfocuswidget(3) - Linux man page

## Name

XtGetKeyboardFocusWidget - extension event handling

## Syntax

Widget XtGetKeyboardFocusWidget(Widget *widget* );

## Arguments

*widget*

Specifies the widget for this event handler. Must be of class Core or any subclass thereof.

## Description

*XtGetKeyboardFocusWidget* function returns the widget that would be the end result of keyboard event forwarding for a keyboard event for the specified widget.

## See Also

**[xtinserteventtypehandler](https://linux.die.net/man/3/xtinserteventtypehandler)** (3), **[xtremoveeventtypehandler](https://linux.die.net/man/3/xtremoveeventtypehandler)** (3), **[xtregisterextensionselector](https://linux.die.net/man/3/xtregisterextensionselector)** (3), **[xtseteventdispatcher](https://linux.die.net/man/3/xtseteventdispatcher)** (3), **[xtdispatcheventtowidget](https://linux.die.net/man/3/xtdispatcheventtowidget)** (3) *  
X Toolkit Intrinsics - C Language Interface  
Xlib - C Language X Interface*