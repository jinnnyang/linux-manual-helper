---
title: xosd_set_shadow_offset(3) - Linux man page
source: "https://linux.die.net/man/3/xosd_set_shadow_offset"
---

# xosd_set_shadow_offset(3) - Linux man page

## Name

xosd_set_shadow_offset - Change the shadow-offset of the XOSD window

## Synopsis

**#include <xosd.h>**

**int xosd_set_shadow_offset (xosd*** *osd* **, int** *shadow_offset* **);**

## Description

To increase readability (and 'cos it looks cool) a black shadow is drawn beneath the main XOSD window. **xosd_set_shadow_offset** changes the size of this shadow by altering how many pixels the shadow is offset (to the bottom-right) from the main display. One to four pixels usually is sufficient to get a good effect.

## Arguments

*osd*
: The on-screen display object to act on.

*shadow_offset*
: Offset of black shadow from main text, in pixels.

## Return Value

On success, a zero is returned. On error, -1 is returned.

## See Also

***xosd_init** (3xosd)* , ***xosd_display** (3xosd)*