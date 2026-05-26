---
title: "vga_initcursor(3): initialize mouse cursor - Linux man page"
source: "https://linux.die.net/man/3/vga_initcursor"
---

# vga_initcursor(3) - Linux man page

## Name

vga_initcursor - initialize mouse cursor

## Synopsis

**#include <vga.h>**

**int vga_initcursor(int sw);**

## Description

if **sw** is non-zero, this initializes the software cursor. Otherwise calls the chipset driver's cursor init function. If the driver supports does not support a hardware cursor, a software cursor is used.

## Return Value

**vga_initcursor** returns zero if a software cursor is used, and non-zero if hardware cursor is used.

## See Also

***[svgalib](https://linux.die.net/man/7/svgalib)** (7)* , ***[mouse_init](https://linux.die.net/man/3/mouse_init)** (3)* , ***[vga_selectcursor](https://linux.die.net/man/3/vga_selectcursor)** (3)* , ***[vga_showcursor](https://linux.die.net/man/3/vga_showcursor)** (3)* , ***[vga_setcursorposition](https://linux.die.net/man/3/vga_setcursorposition)** (3)* , ***[vga_setcursorimage](https://linux.die.net/man/3/vga_setcursorimage)** (3)* ,

## Author

This manual page written by Matan Ziv-Av <[matan@svgalib.org](mailto:matan@svgalib.org)>.