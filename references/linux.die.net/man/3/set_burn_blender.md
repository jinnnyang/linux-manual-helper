---
title: set_burn_blender(3) - Linux man page
source: "https://linux.die.net/man/3/set_burn_blender"
---

# set_burn_blender(3) - Linux man page

## Name

set_burn_blender - Enables a burn blender mode. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**void set_burn_blender(int r, int g, int b, int a);**

## Description

Enables a burn blender mode for combining translucent or lit truecolor pixels. Here the lightness values of the colours of the source image reduce the lightness of the destination image, darkening the image.

## See Also

***[set_trans_blender](https://linux.die.net/man/3/set_trans_blender)** (3)* , ***[drawing_mode](https://linux.die.net/man/3/drawing_mode)** (3)*