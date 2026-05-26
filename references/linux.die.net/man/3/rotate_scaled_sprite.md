---
title: rotate_scaled_sprite(3) - Linux man page
source: "https://linux.die.net/man/3/rotate_scaled_sprite"
---

# rotate_scaled_sprite(3) - Linux man page

## Name

rotate_scaled_sprite - Rotates and stretches a sprite. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**void rotate_scaled_sprite(BITMAP *bmp, BITMAP *sprite, int x, int y, fixed angle, fixed scale);**

## Description

Like rotate_sprite(), but stretches or shrinks the image at the same time as rotating it.

## See Also

***[rotate_sprite](https://linux.die.net/man/3/rotate_sprite)** (3)* , ***[rotate_scaled_sprite_v_flip](https://linux.die.net/man/3/rotate_scaled_sprite_v_flip)** (3)* , ***[pivot_scaled_sprite](https://linux.die.net/man/3/pivot_scaled_sprite)** (3)* , ***[pivot_scaled_sprite_v_flip](https://linux.die.net/man/3/pivot_scaled_sprite_v_flip)** (3)*