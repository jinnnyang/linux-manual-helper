---
title: set_dodge_blender(3) - Linux man page
source: "https://linux.die.net/man/3/set_dodge_blender"
---

# set_dodge_blender(3) - Linux man page

## Name

set_dodge_blender - Enables a dodge blender mode. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**void set_dodge_blender(int r, int g, int b, int a);**

## Description

Enables a dodge blender mode for combining translucent or lit truecolor pixels. The lightness of colours in the source lighten the colours of the destination. White has the most effect; black has none.

## See Also

***[set_trans_blender](https://linux.die.net/man/3/set_trans_blender)** (3)* , ***[drawing_mode](https://linux.die.net/man/3/drawing_mode)** (3)*