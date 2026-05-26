---
title: xtinitializewidgetclass(3) - Linux man page
source: "https://linux.die.net/man/3/xtinitializewidgetclass"
---

# xtinitializewidgetclass(3) - Linux man page

## Name

XtInitializeWidgetClass - initialize a widget class

## Syntax

void XtInitializeWidgetClass(WidgetClass *object_class* );

## Arguments

*object_class*

: Specifies the object class to initialize.

## Description

If the specified widget class is already initialized, *XtInitializeWidgetClass* returns immediately.

If the class initialization procedure registers type converters, these type converters are not available until the first object of the class or subclass is created or *XtInitializeWidgetClass* is called.

## See Also

*X Toolkit Intrinsics - C Language Interface  
Xlib - C Language X Interface*