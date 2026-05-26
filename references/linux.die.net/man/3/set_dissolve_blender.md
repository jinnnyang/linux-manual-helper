---
title: set_dissolve_blender(3) - Linux man page
source: "https://linux.die.net/man/3/set_dissolve_blender"
---

# set_dissolve_blender(3) - Linux man page

## Name

set_dissolve_blender - Enables a dissolve blender mode. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**void set_dissolve_blender(int r, int g, int b, int a);**

## Description

Enables a dissolve blender mode for combining translucent or lit truecolor pixels. Randomly replaces the colours of some pixels in the destination image with those of the source image. The number of pixels replaced depends on the alpha value (higher value, more pixels replaced; you get the idea :).

## See Also

***[set_trans_blender](https://linux.die.net/man/3/set_trans_blender)** (3)* , ***[drawing_mode](https://linux.die.net/man/3/drawing_mode)** (3)*