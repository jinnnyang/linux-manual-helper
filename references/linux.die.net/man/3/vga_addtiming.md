---
title: vga_addtiming(3) - Linux man page
source: "https://linux.die.net/man/3/vga_addtiming"
---

# vga_addtiming(3) - Linux man page

## Name

vga_addtiming - add a timing line to svgalib user timing list

## Synopsis

**#include <vga.h>**

**int vga_addtiming(int pixelClock, int HDisplay, int HSyncStart, int HSyncEnd, int HTotal, int VDisplay, int VSyncStart, intVSyncEnd, int VTotal, int flags);**

## **Description**

**Adds the given line of mode timing to the table of user timing, as if the line is in the config file. For a description of the parameters' meaning, see ***[libvga.config](https://linux.die.net/man/5/libvga.config)** (5)***

## See Also

***[vga_addmode](https://linux.die.net/man/3/vga_addmode)** (3) **[vga_guesstiming](https://linux.die.net/man/3/vga_guesstiming)** (3) **addmodetest** (6) **[libvga.config](https://linux.die.net/man/5/libvga.config)** (5)*

## Author

This manual page was written by Matan Ziv-Av