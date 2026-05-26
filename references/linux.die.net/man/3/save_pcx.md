---
title: save_pcx(3) - Linux man page
source: "https://linux.die.net/man/3/save_pcx"
---

# save_pcx(3) - Linux man page

## Name

save_pcx - Saves a bitmap into a PCX file. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**int save_pcx(const char *filename, BITMAP *bmp, const RGB *pal);**

## Description

Writes a bitmap into a 256-color or 24-bit truecolor PCX file.

## Return Value

Returns non-zero on error.

## See Also

***[save_bitmap](https://linux.die.net/man/3/save_bitmap)** (3)*

## Referenced By

**[save_pcx_pf](https://linux.die.net/man/3/save_pcx_pf)** (3)