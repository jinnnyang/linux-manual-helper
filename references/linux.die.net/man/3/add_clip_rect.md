---
title: add_clip_rect(3) - Linux man page
source: "https://linux.die.net/man/3/add_clip_rect"
---

# add_clip_rect(3) - Linux man page

## Name

add_clip_rect - Intersects a bitmap's clipping rectangle with the given area. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**void add_clip_rect(BITMAP *bitmap, int x1, int y1, int x2, int y2);**

## Description

Sets the clipping rectangle of the specified bitmap as the intersection of its current clipping rectangle and the rectangle described by the four coordinates.

## See Also

***[set_clip_rect](https://linux.die.net/man/3/set_clip_rect)** (3)* , ***[get_clip_rect](https://linux.die.net/man/3/get_clip_rect)** (3)* , ***[set_clip_state](https://linux.die.net/man/3/set_clip_state)** (3)* , ***[get_clip_state](https://linux.die.net/man/3/get_clip_state)** (3)*