---
title: "xosd_set_pos(3): Change position of XOSD window - Linux man page"
source: "https://linux.die.net/man/3/xosd_set_pos"
---

# xosd_set_pos(3) - Linux man page

## Name

xosd_set_pos - Change the position of the XOSD window

## Synopsis

**#include <xosd.h>**

**int xosd_set_pos (xosd*** *osd* **, xosd_pos** *pos* **);**

## Description

**xosd_set_pos** changes the position of the XOSD window, which was initially set when ***xosd_init** (3xosd)* was called.

## Arguments

*osd*
: The on-screen display object to act on.

*pos*
: One of **XOSD_top** or **XOSD_bottom** (for the top or the bottom of the screen respectively).

## Return Value

On success, a zero is returned. On error, -1 is returned.

## See Also

***xosd_init** (3xosd) **xosd_set_offset** (3xosd)*