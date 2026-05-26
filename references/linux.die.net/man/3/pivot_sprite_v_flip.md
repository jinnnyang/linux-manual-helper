---
title: pivot_sprite_v_flip(3) - Linux man page
source: "https://linux.die.net/man/3/pivot_sprite_v_flip"
---

# pivot_sprite_v_flip(3) - Linux man page

## Name

pivot_sprite_v_flip - Rotates and flips a sprite around a specified point. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**void pivot_sprite_v_flip(BITMAP *bmp, BITMAP *sprite, int x, int y, int cx, int cy, fixed angle);**

## Description

Like rotate_sprite_v_flip(), but aligns the point in the sprite given by (cx, cy) to (x, y) in the bitmap, then rotates around this point.

## See Also

***[rotate_sprite](https://linux.die.net/man/3/rotate_sprite)** (3)* , ***[rotate_sprite_v_flip](https://linux.die.net/man/3/rotate_sprite_v_flip)** (3)* , ***[pivot_sprite](https://linux.die.net/man/3/pivot_sprite)** (3)* , ***[exsprite](https://linux.die.net/man/3/exsprite)** (3)*