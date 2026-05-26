---
title: set_invert_blender(3) - Linux man page
source: "https://linux.die.net/man/3/set_invert_blender"
---

# set_invert_blender(3) - Linux man page

## Name

set_invert_blender - Enables an invert blender mode. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**void set_invert_blender(int r, int g, int b, int a);**

## Description

Enables an invert blender mode for combining translucent or lit truecolor pixels. Blends the inverse (or negative) colour of the source with the destination.

## See Also

***[set_trans_blender](https://linux.die.net/man/3/set_trans_blender)** (3)* , ***[drawing_mode](https://linux.die.net/man/3/drawing_mode)** (3)*