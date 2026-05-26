---
title: get_palette_range(3) - Linux man page
source: "https://linux.die.net/man/3/get_palette_range"
---

# get_palette_range(3) - Linux man page

## Name

get_palette_range - Retrieves a specific palette range. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**void get_palette_range(PALETTE p, int from, int to);**

## Description

Retrieves the palette entries between from and to (inclusive: pass 0 and 255 to get the entire palette).

## See Also

***[get_palette](https://linux.die.net/man/3/get_palette)** (3)* , ***[set_palette_range](https://linux.die.net/man/3/set_palette_range)** (3)*