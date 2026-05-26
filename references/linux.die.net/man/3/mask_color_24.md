---
title: mask_color_24(3) - Linux man page
source: "https://linux.die.net/man/3/mask_color_24"
---

# mask_color_24(3) - Linux man page

## Name

MASK_COLOR_8, MASK_COLOR_15, MASK_COLOR_16, MASK_COLOR_24, MASK_COLOR_32 - Constant representing the mask value in sprites. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**#define MASK_COLOR_8 0**

**#define MASK_COLOR_15 (5.5.5 pink)**

**#define MASK_COLOR_16 (5.6.5 pink)**

**#define MASK_COLOR_24 (8.8.8 pink)**

**#define MASK_COLOR_32 (8.8.8 pink)**

## Description

Constants representing the colors used to mask transparent sprite pixels for each color depth. In 256-color resolutions this is zero, and in truecolor modes it is bright pink (maximum red and blue, zero green).

## See Also

***[bitmap_mask_color](https://linux.die.net/man/3/bitmap_mask_color)** (3)* , ***[makecol](https://linux.die.net/man/3/makecol)** (3)* , ***[draw_sprite](https://linux.die.net/man/3/draw_sprite)** (3)* , ***[masked_blit](https://linux.die.net/man/3/masked_blit)** (3)*