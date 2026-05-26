---
title: xcmsdefaultccc(3) - Linux man page
source: "https://linux.die.net/man/3/xcmsdefaultccc"
---

# xcmsdefaultccc(3) - Linux man page

## Name

XcmsDefaultCCC - obtain the default CCC for a screen

## Syntax

XcmsCCC XcmsDefaultCCC(Display * *display* , int *screen_number* );

## Arguments

*display*

Specifies the connection to the X server.
*screen_number*
: Specifies the appropriate screen number on the host server.

## Description

The *XcmsDefaultCCC* function returns the default CCC for the specified screen. Its visual is the default visual of the screen. Its initial gamut compression and white point adjustment procedures as well as the associated client data are implementation specific.

## See Also

**[displayofccc](https://linux.die.net/man/3/displayofccc)** (3), **[xcmscccofcolormap](https://linux.die.net/man/3/xcmscccofcolormap)** (3), **[xcmsconvertcolors](https://linux.die.net/man/3/xcmsconvertcolors)** (3), **[xcmscreateccc](https://linux.die.net/man/3/xcmscreateccc)** (3), **[xcmssetwhitepoint](https://linux.die.net/man/3/xcmssetwhitepoint)** (3) *  
Xlib - C Language X Interface*