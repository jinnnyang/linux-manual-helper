---
title: xmsetfontunits(3) - Linux man page
source: "https://linux.die.net/man/3/xmsetfontunits"
---

# xmsetfontunits(3) - Linux man page

## Name

**XmSetFontUnits** - A function that sets the font unit value for a display

## Synopsis

```
#include <Xm/Xm.h>
 void XmSetFontUnits (
 Display * display ,
 int h_value ,
 int v_value );
```

## Description

**XmSetFontUnits** provides an external function to initialize font unit values. Applications may want to specify resolution-independent data based on a global font size. This function must be called before any widgets with resolution-independent data are created. See the **XmNunitType** resource description in the reference pages for **XmGadget** , **XmManager** , and **XmPrimitive** for more information on resolution independence.

This function sets the font units for all screens on the display.

**NOTE: XmSetFontUnits** is obsolete and exists for compatibility with previous releases. Instead of using this function, provide initial values or call **XtSetValues** for the XmScreen resources **XmNhorizontalFontUnit** and **XmNverticalFontUnit** .

*display*

Defines the display for which this font unit value is to be applied.

*h_value*

Specifies the value to be used for horizontal units in the conversion calculations.

*h_value*

Specifies the value to be used for vertical units in the conversion calculations.

## Related

**[xmconvertunits](https://linux.die.net/man/3/xmconvertunits)** (3), **[xmsetfontunit](https://linux.die.net/man/3/xmsetfontunit)** (3), **[xmgadget](https://linux.die.net/man/3/xmgadget)** (3), **[xmmanager](https://linux.die.net/man/3/xmmanager)** (3), **[xmprimitive](https://linux.die.net/man/3/xmprimitive)** (3), and **[xmscreen](https://linux.die.net/man/3/xmscreen)** (3).

## Referenced By

**[xmconvertstringtounits](https://linux.die.net/man/3/xmconvertstringtounits)** (3)