---
title: rotate_scaled_sprite_v_flip(3) - Linux man page
source: "https://linux.die.net/man/3/rotate_scaled_sprite_v_flip"
---

# rotate_scaled_sprite_v_flip(3) - Linux man page

## Name

rotate_scaled_sprite_v_flip - Rotates, stretches and flips a sprite. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**void rotate_scaled_sprite_v_flip(BITMAP *bmp, BITMAP *sprite, int x, int y, fixed angle, fixed scale);**

## Description

Draws the sprite, similar to rotate_scaled_sprite() except that it flips the sprite vertically first.

## See Also

***[rotate_sprite](https://linux.die.net/man/3/rotate_sprite)** (3)* , ***[rotate_scaled_sprite](https://linux.die.net/man/3/rotate_scaled_sprite)** (3)* , ***[rotate_sprite_v_flip](https://linux.die.net/man/3/rotate_sprite_v_flip)** (3)*

## Referenced By

**[pivot_scaled_sprite_v_flip](https://linux.die.net/man/3/pivot_scaled_sprite_v_flip)** (3)