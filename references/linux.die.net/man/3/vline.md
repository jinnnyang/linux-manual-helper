---
title: vline(3) - Linux man page
source: "https://linux.die.net/man/3/vline"
---

# vline(3) - Linux man page

## Name

vline - Draws a vertical line onto the bitmap. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**void vline(BITMAP *bmp, int x, int y1, int y2, int color);**

## Description

Draws a vertical line onto the bitmap, from point (x, y1) to (x, y2).

Note: vline() is implemented as an alias to another function. See ALLEGRO_NO_VHLINE_ALIAS in the 'Differences between platforms' section for details.

## See Also

***[hline](https://linux.die.net/man/3/hline)** (3)* , ***[line](https://linux.die.net/man/3/line)** (3)* , ***[drawing_mode](https://linux.die.net/man/3/drawing_mode)** (3)* , ***[makecol](https://linux.die.net/man/3/makecol)** (3)* , ***[exrgbhsv](https://linux.die.net/man/3/exrgbhsv)** (3)* , ***[exscroll](https://linux.die.net/man/3/exscroll)** (3)* , ***[extruec](https://linux.die.net/man/3/extruec)** (3)*

## Referenced By

**[fastline](https://linux.die.net/man/3/fastline)** (3)