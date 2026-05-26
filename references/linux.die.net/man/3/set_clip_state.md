---
title: set_clip_state(3) - Linux man page
source: "https://linux.die.net/man/3/set_clip_state"
---

# set_clip_state(3) - Linux man page

## Name

set_clip_state - Turns on or off the clipping of a bitmap. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**void set_clip_state(BITMAP *bitmap, int state)**

## Description

Turns on (if state is non-zero) or off (if state is zero) clipping for the specified bitmap. Turning clipping off may slightly speed up some drawing operations (usually a negligible difference, although every little helps) but will result in your program dying a horrible death if you try to draw beyond the edges of the bitmap.

## See Also

***[set_clip_rect](https://linux.die.net/man/3/set_clip_rect)** (3)* , ***[get_clip_rect](https://linux.die.net/man/3/get_clip_rect)** (3)* , ***[add_clip_rect](https://linux.die.net/man/3/add_clip_rect)** (3)* , ***[get_clip_state](https://linux.die.net/man/3/get_clip_state)** (3)*

## Referenced By

**[is_inside_bitmap](https://linux.die.net/man/3/is_inside_bitmap)** (3)