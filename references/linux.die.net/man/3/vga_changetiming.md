---
title: vga_changetiming(3) - Linux man page
source: "https://linux.die.net/man/3/vga_changetiming"
---

# vga_changetiming(3) - Linux man page

## Name

vga_changetiming - change the current timing parameters.

## Synopsis

**#include <vga.h>**

**int vga_addtiming(int pixelClock, int HDisplay, int HSyncStart, int HSyncEnd, int HTotal, int VDisplay, int VSyncStart, int VSyncEnd, int VTotal, int flags);**

## **Description**

**Changes the value of the current timing parameters by the given values. No checks are made to see if the new timing are within monitor or card specs. See ***[svidtune](https://linux.die.net/man/6/svidtune)** (6)* for an example of using this.**

## See Also

***[vga_getcurrenttiming](https://linux.die.net/man/3/vga_getcurrenttiming)** (3) **[svidtune](https://linux.die.net/man/6/svidtune)** (6)*

## Author

This manual page was written by Matan Ziv-Av