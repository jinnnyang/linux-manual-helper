---
title: "xsetsubwindowmode(3): GC convenience routines - Linux man page"
source: "https://linux.die.net/man/3/xsetsubwindowmode"
---

# xsetsubwindowmode(3) - Linux man page

## Name

XSetArcMode, XSetSubwindowMode, XSetGraphicsExposure - GC convenience routines

## Syntax

int XSetArcMode(Display * *display* , GC *gc* , int *arc_mode* );

int XSetSubwindowMode(Display * *display* , GC *gc* , int *subwindow_mode* );
int XSetGraphicsExposures(Display * *display* , GC *gc* , Bool *graphics_exposures* );

## Arguments

*arc_mode*

Specifies the arc mode. You can pass *ArcChord* or *ArcPieSlice* .

*display*

Specifies the connection to the X server.

*gc*

Specifies the GC.
*graphics_exposures*
: Specifies a Boolean value that indicates whether you want *GraphicsExpose* and *NoExpose* events to be reported when calling *XCopyArea* and *XCopyPlane* with this GC.

*subwindow_mode*
: Specifies the subwindow mode. You can pass *ClipByChildren* or *IncludeInferiors* .

## Description

The *XSetArcMode* function sets the arc mode in the specified GC.

*XSetArcMode* can generate *BadAlloc* , *BadGC* , and *BadValue* errors.

The *XSetSubwindowMode* function sets the subwindow mode in the specified GC.

*XSetSubwindowMode* can generate *BadAlloc* , *BadGC* , and *BadValue* errors.

The *XSetGraphicsExposures* function sets the graphics-exposures flag in the specified GC.

*XSetGraphicsExposures* can generate *BadAlloc* , *BadGC* , and *BadValue* errors.

## Diagnostics

*BadAlloc*

The server failed to allocate the requested resource or server memory.

*BadGC*

A value for a GContext argument does not name a defined GContext.

*BadValue*

Some numeric value falls outside the range of values accepted by the request. Unless a specific range is specified for an argument, the full range defined by the argument's type is accepted. Any argument defined as a set of alternatives can generate this error.

## See Also

**[xcopyarea](https://linux.die.net/man/3/xcopyarea)** (3), **[xcreategc](https://linux.die.net/man/3/xcreategc)** (3), **[xquerybestsize](https://linux.die.net/man/3/xquerybestsize)** (3), **[xsetcliporigin](https://linux.die.net/man/3/xsetcliporigin)** (3), **[xsetfillstyle](https://linux.die.net/man/3/xsetfillstyle)** (3), **[xsetfont](https://linux.die.net/man/3/xsetfont)** (3), **[xsetlineattributes](https://linux.die.net/man/3/xsetlineattributes)** (3), **[xsetstate](https://linux.die.net/man/3/xsetstate)** (3), **[xsettile](https://linux.die.net/man/3/xsettile)** (3) *  
Xlib - C Language X Interface*