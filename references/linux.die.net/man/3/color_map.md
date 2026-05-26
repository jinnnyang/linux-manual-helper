---
title: color_map(3) - Linux man page
source: "https://linux.die.net/man/3/color_map"
---

# color_map(3) - Linux man page

## Name

color_map - Global pointer to the color mapping table. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**extern COLOR_MAP *color_map;**

## Description

Global pointer to the color mapping table. You must allocate your own COLOR_MAP either statically or dynamically and set color_map to it before using any translucent or lit drawing functions in a 256-color video mode! Example:

```
color_map = malloc(sizeof(COLOR_MAP));
if (!color_map)
   abort_on_error("Not enough memory for color map!");
```

## See Also

***[create_color_table](https://linux.die.net/man/3/create_color_table)** (3)* , ***[create_light_table](https://linux.die.net/man/3/create_light_table)** (3)* , ***[create_trans_table](https://linux.die.net/man/3/create_trans_table)** (3)* , ***[create_blender_table](https://linux.die.net/man/3/create_blender_table)** (3)* , ***[set_trans_blender](https://linux.die.net/man/3/set_trans_blender)** (3)* , ***[draw_trans_sprite](https://linux.die.net/man/3/draw_trans_sprite)** (3)* , ***[draw_lit_sprite](https://linux.die.net/man/3/draw_lit_sprite)** (3)* , ***[draw_gouraud_sprite](https://linux.die.net/man/3/draw_gouraud_sprite)** (3)* , ***[drawing_mode](https://linux.die.net/man/3/drawing_mode)** (3)* , ***[ex3d](https://linux.die.net/man/3/ex3d)** (3)* , ***[excolmap](https://linux.die.net/man/3/excolmap)** (3)* , ***[exlights](https://linux.die.net/man/3/exlights)** (3)* , ***[exshade](https://linux.die.net/man/3/exshade)** (3)* , ***[extrans](https://linux.die.net/man/3/extrans)** (3)*

## Referenced By

**[draw_lit_rle_sprite](https://linux.die.net/man/3/draw_lit_rle_sprite)** (3), **[draw_trans_rle_sprite](https://linux.die.net/man/3/draw_trans_rle_sprite)** (3), **[pal_size](https://linux.die.net/man/3/pal_size)** (3), **[polytype_ptex_lit](https://linux.die.net/man/3/polytype_ptex_lit)** (3), **[set_blender_mode](https://linux.die.net/man/3/set_blender_mode)** (3)