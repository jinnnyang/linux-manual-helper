---
title: "xsetfillrule(3): GC convenience routines - Linux man page"
source: "https://linux.die.net/man/3/xsetfillrule"
---

# xsetfillrule(3) - Linux man page

## Name

XSetFillStyle, XSetFillRule - GC convenience routines

## Syntax

int XSetFillStyle(Display * *display* , GC *gc* , int *fill_style* );

int XSetFillRule(Display * *display* , GC *gc* , int *fill_rule* );

## Arguments

*display*

Specifies the connection to the X server.

*fill_rule*

Specifies the fill-rule you want to set for the specified GC. You can pass *EvenOddRule* or *WindingRule* .
*fill_style*
: Specifies the fill-style you want to set for the specified GC. You can pass *FillSolid* , *FillTiled* , *FillStippled* , or *FillOpaqueStippled* .

*gc*

Specifies the GC.

## Description

The *XSetFillStyle* function sets the fill-style in the specified GC.

*XSetFillStyle* can generate *BadAlloc* , *BadGC* , and *BadValue* errors.

The *XSetFillRule* function sets the fill-rule in the specified GC.

*XSetFillRule* can generate *BadAlloc* , *BadGC* , and *BadValue* errors.

## Diagnostics

*BadAlloc*

The server failed to allocate the requested resource or server memory.

*BadGC*

A value for a GContext argument does not name a defined GContext.

*BadValue*

Some numeric value falls outside the range of values accepted by the request. Unless a specific range is specified for an argument, the full range defined by the argument's type is accepted. Any argument defined as a set of alternatives can generate this error.

## See Also

**[xcreategc](https://linux.die.net/man/3/xcreategc)** (3), **[xquerybestsize](https://linux.die.net/man/3/xquerybestsize)** (3), **[xsetarcmode](https://linux.die.net/man/3/xsetarcmode)** (3), **[xsetcliporigin](https://linux.die.net/man/3/xsetcliporigin)** (3), **[xsetfont](https://linux.die.net/man/3/xsetfont)** (3), **[xsetlineattributes](https://linux.die.net/man/3/xsetlineattributes)** (3), **[xsetstate](https://linux.die.net/man/3/xsetstate)** (3), **[xsettile](https://linux.die.net/man/3/xsettile)** (3) *  
Xlib - C Language X Interface*