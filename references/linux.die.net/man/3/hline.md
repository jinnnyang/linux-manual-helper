---
title: hline(3) - Linux man page
source: "https://linux.die.net/man/3/hline"
---

# hline(3) - Linux man page

## Name

hline - Draws a horizontal line onto the bitmap. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**void hline(BITMAP *bmp, int x1, int y, int x2, int color);**

## Description

Draws a horizontal line onto the bitmap, from point (x1, y) to (x2, y).

Note: hline() is implemented as an alias to another function. See ALLEGRO_NO_VHLINE_ALIAS in the 'Differences between platforms' section for details.

## See Also

***[vline](https://linux.die.net/man/3/vline)** (3)* , ***[line](https://linux.die.net/man/3/line)** (3)* , ***[drawing_mode](https://linux.die.net/man/3/drawing_mode)** (3)* , ***[makecol](https://linux.die.net/man/3/makecol)** (3)* , ***[exsprite](https://linux.die.net/man/3/exsprite)** (3)*

## Referenced By

**[fastline](https://linux.die.net/man/3/fastline)** (3)