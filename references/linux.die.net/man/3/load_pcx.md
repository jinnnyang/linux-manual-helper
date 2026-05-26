---
title: load_pcx(3) - Linux man page
source: "https://linux.die.net/man/3/load_pcx"
---

# load_pcx(3) - Linux man page

## Name

load_pcx - Loads a PCX bitmap from a file. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**BITMAP *load_pcx(const char *filename, RGB *pal);**

## Description

Loads a 256-color or 24-bit truecolor PCX file.

## Return Value

Returns a pointer to the bitmap or NULL on error. Remember that you are responsible for destroying the bitmap when you are finished with it to avoid memory leaks.

## See Also

***[load_bitmap](https://linux.die.net/man/3/load_bitmap)** (3)* , ***[expackf](https://linux.die.net/man/3/expackf)** (3)* , ***[exscale](https://linux.die.net/man/3/exscale)** (3)*

## Referenced By

**[load_pcx_pf](https://linux.die.net/man/3/load_pcx_pf)** (3)