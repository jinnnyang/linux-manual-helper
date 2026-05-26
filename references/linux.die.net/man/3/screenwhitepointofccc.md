---
title: screenwhitepointofccc(3) - Linux man page
source: "https://linux.die.net/man/3/screenwhitepointofccc"
---

# screenwhitepointofccc(3) - Linux man page

## Name

DisplayOfCCC, VisualOfCCC, ScreenNumberOfCCC, ScreenWhitePointOfCCC, ClientWhitePointOfCCC - Color Conversion Context macros

## Syntax

Display *DisplayOfCCC(XcmsCCC *ccc* );

Visual *VisualOfCCC(XcmsCCC *ccc* );
int ScreenNumberOfCCC(XcmsCCC *ccc* );
XcmsColor *ScreenWhitePointOfCCC(XcmsCCC *ccc* );
XcmsColor *ClientWhitePointOfCCC(XcmsCCC *ccc* );

## Arguments

*ccc*

Specifies the CCC.

## Description

The *DisplayOfCCC* macro returns the display associated with the specified CCC.

The *VisualOfCCC* macro returns the visual associated with the specified CCC.

The *ScreenNumberOfCCC* macro returns the number of the screen associated with the specified CCC.

The *ScreenWhitePointOfCCC* macro returns the screen white point of the screen associated with the specified CCC.

The *ClientWhitePointOfCCC* macro returns the client white point of the screen associated with the specified CCC.

## See Also

**[xcmscccofcolormap](https://linux.die.net/man/3/xcmscccofcolormap)** (3), **[xcmsconvertcolors](https://linux.die.net/man/3/xcmsconvertcolors)** (3), **[xcmscreateccc](https://linux.die.net/man/3/xcmscreateccc)** (3), **[xcmsdefaultccc](https://linux.die.net/man/3/xcmsdefaultccc)** (3), **[xcmssetwhitepoint](https://linux.die.net/man/3/xcmssetwhitepoint)** (3) *  
Xlib - C Language X Interface*