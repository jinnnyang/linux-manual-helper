---
title: spline(3) - Linux man page
source: "https://linux.die.net/man/3/spline"
---

# spline(3) - Linux man page

## Name

spline - Draws a bezier spline using four control points. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**void spline(BITMAP *bmp, const int points[8], int color);**

## Description

Draws a bezier spline using the four control points specified in the points array. Read the description of calc_spline() for information on how to build the points array.

## See Also

***[calc_spline](https://linux.die.net/man/3/calc_spline)** (3)* , ***[drawing_mode](https://linux.die.net/man/3/drawing_mode)** (3)* , ***[makecol](https://linux.die.net/man/3/makecol)** (3)* , ***[exspline](https://linux.die.net/man/3/exspline)** (3)*