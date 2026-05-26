---
title: rotate_sprite(3) - Linux man page
source: "https://linux.die.net/man/3/rotate_sprite"
---

# rotate_sprite(3) - Linux man page

## Name

rotate_sprite - Rotates a sprite. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**void rotate_sprite(BITMAP *bmp, BITMAP *sprite, int x, int y, fixed angle);**

## Description

Draws the sprite image onto the bitmap. It is placed with its top left corner at the specified position, then rotated by the specified angle around its centre. The angle is a fixed point 16.16 number in the same format used by the fixed point trig routines, with 256 equal to a full circle, 64 a right angle, etc. All rotation functions can draw between any two bitmaps, even screen bitmaps or bitmaps of different color depth.

Positive increments of the angle will make the sprite rotate clockwise on the screen, as demonstrated by the Allegro example.

## See Also

***[draw_sprite](https://linux.die.net/man/3/draw_sprite)** (3)* , ***[rotate_scaled_sprite](https://linux.die.net/man/3/rotate_scaled_sprite)** (3)* , ***[rotate_sprite_v_flip](https://linux.die.net/man/3/rotate_sprite_v_flip)** (3)* , ***[rotate_scaled_sprite_v_flip](https://linux.die.net/man/3/rotate_scaled_sprite_v_flip)** (3)* , ***[pivot_sprite](https://linux.die.net/man/3/pivot_sprite)** (3)* , ***[pivot_sprite_v_flip](https://linux.die.net/man/3/pivot_sprite_v_flip)** (3)* , ***[pivot_scaled_sprite](https://linux.die.net/man/3/pivot_scaled_sprite)** (3)* , ***[pivot_scaled_sprite_v_flip](https://linux.die.net/man/3/pivot_scaled_sprite_v_flip)** (3)* , ***[itofix](https://linux.die.net/man/3/itofix)** (3)* , ***[exsprite](https://linux.die.net/man/3/exsprite)** (3)*