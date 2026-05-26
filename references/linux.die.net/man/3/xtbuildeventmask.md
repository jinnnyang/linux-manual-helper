---
title: "xtbuildeventmask(3): widget's event mask - Linux man page"
source: "https://linux.die.net/man/3/xtbuildeventmask"
---

# xtbuildeventmask(3) - Linux man page

## Name

XtBuildEventMask - retrieve a widget's event mask

## Syntax

EventMask XtBuildEventMask(Widget *w* );

## Arguments

*w*

Specifies the widget.

## Description

The *XtBuildEventMask* function returns the event mask representing the logical OR of all event masks for event handlers registered on the widget with *XtAddEventHandler* and all event translations, including accelerators, installed on the widget. This is the same event mask stored into the *XSetWindowAttributes* structure by *XtRealizeWidget* and sent to the server when event handlers and translations are installed or removed on the realized widget.

## See Also

**[xtaddeventhandler](https://linux.die.net/man/3/xtaddeventhandler)** (3) *  
X Toolkit Intrinsics - C Language Interface  
Xlib - C Language X Interface*