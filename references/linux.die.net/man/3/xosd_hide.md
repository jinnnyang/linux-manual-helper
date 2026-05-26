---
title: "xosd_hide(3): hide XOSD window - Linux man page"
source: "https://linux.die.net/man/3/xosd_hide"
---

# xosd_hide(3) - Linux man page

## Name

xosd_hide - hide the XOSD window

## Synopsis

**#include <xosd.h>**

**int xosd_hide (xosd*** *osd* **);**

## Description

**xosd_hide** hides (unmaps) the *xosd* window. Call ***xosd_show** (3xosd)* to make the window visible again.

When ***xosd_display** (3xosd)* is called data will be shown until the pre-set time has elapsed. By calling **xosd_hide** the window is prematurely removed from the display.

## Arguments

*osd*
: The on-screen display object to act on.

## Return Value

On success, a zero is returned. On error, -1 is returned.

## See Also

***xosd_init** (3xosd)* , ***xosd_display** (3xosd)* , ***xosd_show** (3xosd)*