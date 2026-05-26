---
title: vga_guesstiming(3) - Linux man page
source: "https://linux.die.net/man/3/vga_guesstiming"
---

# vga_guesstiming(3) - Linux man page

## Name

vga_guesstiming - calculate a timing line for the given resolution

## Synopsis

**#include <vga.h>**

**int vga_guesstiming(int x, int y, int clue, int arg);**

## Description

Calculates a timing line for a **x*y** resolution, according to the value of **clue.**

## Calculation Methods

If **clue** is 0, then the aspect ratio for the requested mode ( **x:y** ) must be 4:3. A mode with the same aspect ratio closest to the requested, while still having a higher resolution is found, and then scaled down to the requested mode.

If **clue** is 1, then the aspect ratio for the requested mode ( **x:y** ) must be 4:3. A mode with the same aspect ratio closest to the requested, while still having a lower resolution is found, and then scaled down to the requested mode.

## Bugs

No guarantee that a modeline will be created, or that a created modeline will be usefull is given.

## See Also

***[vga_addmode](https://linux.die.net/man/3/vga_addmode)** (3) **[vga_addtiming](https://linux.die.net/man/3/vga_addtiming)** (3) **addmodetest** (6)*

## Author

This manual page was written by Matan Ziv-Av