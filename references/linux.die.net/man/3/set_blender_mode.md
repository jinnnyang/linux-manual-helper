---
title: set_blender_mode(3) - Linux man page
source: "https://linux.die.net/man/3/set_blender_mode"
---

# set_blender_mode(3) - Linux man page

## Name

set_blender_mode - Specifies a custom set of truecolor blender routines. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**void set_blender_mode(BLENDER_FUNC b15, b16, b24, int r, g, b, a);**

## Description

Specifies a custom set of truecolor blender routines, which can be used to implement whatever special interpolation modes you need. This function shares a single blender between the 24 and 32-bit modes.

## See Also

***[set_blender_mode_ex](https://linux.die.net/man/3/set_blender_mode_ex)** (3)* , ***[set_trans_blender](https://linux.die.net/man/3/set_trans_blender)** (3)* , ***[color_map](https://linux.die.net/man/3/color_map)** (3)* , ***[draw_trans_sprite](https://linux.die.net/man/3/draw_trans_sprite)** (3)* , ***[draw_lit_sprite](https://linux.die.net/man/3/draw_lit_sprite)** (3)* , ***[drawing_mode](https://linux.die.net/man/3/drawing_mode)** (3)*

## Referenced By

**[create_blender_table](https://linux.die.net/man/3/create_blender_table)** (3)