---
title: vga_selectcursor(3) - Linux man page
source: "https://linux.die.net/man/3/vga_selectcursor"
---

# vga_selectcursor(3) - Linux man page

## Name

vga_selectcursor - select mouse cursor pattern

## Synopsis

**#include <vga.h>**

**void vga_selectcursor(int cur);**

## Description

Selects onr of the 16 cursor patterns to display.

## See Also

***[svgalib](https://linux.die.net/man/7/svgalib)** (7)* , ***[mouse_init](https://linux.die.net/man/3/mouse_init)** (3)* , ***[vga_showcursor](https://linux.die.net/man/3/vga_showcursor)** (3)* , ***[vga_initcursor](https://linux.die.net/man/3/vga_initcursor)** (3)* , ***[vga_setcursorposition](https://linux.die.net/man/3/vga_setcursorposition)** (3)* , ***[vga_setcursorimage](https://linux.die.net/man/3/vga_setcursorimage)** (3)* ,

## Author

This manual page written by Matan Ziv-Av <[matan@svgalib.org](mailto:matan@svgalib.org)>.