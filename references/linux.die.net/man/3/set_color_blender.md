---
title: set_color_blender(3) - Linux man page
source: "https://linux.die.net/man/3/set_color_blender"
---

# set_color_blender(3) - Linux man page

## Name

set_color_blender - Enables a color blender mode. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**void set_color_blender(int r, int g, int b, int a);**

## Description

Enables a color blender mode for combining translucent or lit truecolor pixels. Applies only the hue and saturation of the source image to the destination image. The luminance of the destination image is not affected.

## See Also

***[set_trans_blender](https://linux.die.net/man/3/set_trans_blender)** (3)* , ***[drawing_mode](https://linux.die.net/man/3/drawing_mode)** (3)*