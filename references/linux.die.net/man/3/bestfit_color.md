---
title: bestfit_color(3) - Linux man page
source: "https://linux.die.net/man/3/bestfit_color"
---

# bestfit_color(3) - Linux man page

## Name

bestfit_color - Finds a palette color fitting the requested RGB values. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**int bestfit_color(const PALETTE pal, int r, int g, int b);**

## Description

Searches the specified palette for the closest match to the requested color, which are specified in the VGA hardware 0-63 format. Normally you should call makecol8() instead, but this lower level function may be useful if you need to use a palette other than the currently selected one, or specifically don't want to use the rgb_map lookup table.

## Return Value

Returns the index of the palette for the closest match to the requested color.

## See Also

***[makecol8](https://linux.die.net/man/3/makecol8)** (3)*