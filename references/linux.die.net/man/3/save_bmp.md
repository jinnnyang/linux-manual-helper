---
title: save_bmp(3) - Linux man page
source: "https://linux.die.net/man/3/save_bmp"
---

# save_bmp(3) - Linux man page

## Name

save_bmp - Saves a bitmap into a BMP file. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**int save_bmp(const char *filename, BITMAP *bmp, const RGB *pal);**

## Description

Writes a bitmap into a 256-color or 24-bit truecolor BMP file.

## Return Value

Returns non-zero on error.

## See Also

***[save_bitmap](https://linux.die.net/man/3/save_bitmap)** (3)*

## Referenced By

**[save_bmp_pf](https://linux.die.net/man/3/save_bmp_pf)** (3)