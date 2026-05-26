---
title: set_screen_blender(3) - Linux man page
source: "https://linux.die.net/man/3/set_screen_blender"
---

# set_screen_blender(3) - Linux man page

## Name

set_screen_blender - Enables a screen blender mode. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**void set_screen_blender(int r, int g, int b, int a);**

## Description

Enables a screen blender mode for combining translucent or lit truecolor pixels. This blender mode lightens the colour of the destination image by multiplying the inverse of the source and destination colours. Sort of like the opposite of the multiply blender mode.

## See Also

***[set_trans_blender](https://linux.die.net/man/3/set_trans_blender)** (3)* , ***[drawing_mode](https://linux.die.net/man/3/drawing_mode)** (3)*