---
title: generate_optimized_palette(3) - Linux man page
source: "https://linux.die.net/man/3/generate_optimized_palette"
---

# generate_optimized_palette(3) - Linux man page

## Name

generate_optimized_palette - Generates an optimized palette for a bitmap. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**int generate_optimized_palette(BITMAP *bmp, PALETTE pal, const char rsvd[PAL_SIZE]);**

## Description

Generates a 256-color palette suitable for making a reduced color version of the specified truecolor image. The rsvd parameter points to a table indicating which colors it is allowed to modify: zero for free colors which may be set to whatever the optimiser likes, negative values for reserved colors which cannot be used, and positive values for fixed palette entries that must not be changed, but can be used in the optimisation.

## Return Value

Returns the number of different colors recognised in the provided bitmap, zero if the bitmap is not a truecolor image or there wasn't enough memory to perform the operation, and negative if there was any internal error in the color reduction code.

## See Also

***[generate_332_palette](https://linux.die.net/man/3/generate_332_palette)** (3)* , ***[set_color_depth](https://linux.die.net/man/3/set_color_depth)** (3)*

## Referenced By

**[load_bitmap](https://linux.die.net/man/3/load_bitmap)** (3)