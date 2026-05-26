---
title: xosd_set_align(3) - Linux man page
source: "https://linux.die.net/man/3/xosd_set_align"
---

# xosd_set_align(3) - Linux man page

## Name

xosd_set_align - Change the alignment of the XOSD window

## Synopsis

**#include <xosd.h>**

**int xosd_set_align (xosd*** *osd* **, xosd_align** *align* **);**

## Description

**xosd_set_align** changes the alignment of the XOSD window, which is left aligned by default.

## Arguments

*osd*
: The on-screen display object to act on.

*pos*
: One of **XOSD_left** , **XOSD_center** or **XOSD_right** (for the left, center or right of the screen respectively).

## Return Value

On success, a zero is returned. On error, -1 is returned.

## See Also

***xosd_init** (3xosd) **xosd_set_offset** (3xosd) **xosd_set_pos** (3xosd) **xosd** (3xosd)*