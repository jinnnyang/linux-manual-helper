---
title: fli_bitmap(3) - Linux man page
source: "https://linux.die.net/man/3/fli_bitmap"
---

# fli_bitmap(3) - Linux man page

## Name

fli_bitmap - Contains the current frame of the animation. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**extern BITMAP *fli_bitmap;**

## Description

Contains the current frame of the FLI/FLC animation. If there is no open animation, its value will be NULL.

## See Also

***[next_fli_frame](https://linux.die.net/man/3/next_fli_frame)** (3)* , ***[fli_bmp_dirty_from](https://linux.die.net/man/3/fli_bmp_dirty_from)** (3)* , ***[fli_palette](https://linux.die.net/man/3/fli_palette)** (3)*

## Referenced By

**[open_fli](https://linux.die.net/man/3/open_fli)** (3)