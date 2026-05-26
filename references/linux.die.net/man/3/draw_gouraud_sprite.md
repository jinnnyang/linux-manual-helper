---
title: draw_gouraud_sprite(3) - Linux man page
source: "https://linux.die.net/man/3/draw_gouraud_sprite"
---

# draw_gouraud_sprite(3) - Linux man page

## Name

draw_gouraud_sprite - Draws a sprite with gouraud shading. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**void draw_gouraud_sprite(BITMAP *bmp, BITMAP *sprite, int x, int y, int c1, int c2, int c3, int c4);**

## Description

More sophisticated version of draw_lit_sprite(): the 'color' parameter is not constant across the sprite image anymore but interpolated between the four specified corner colors. The corner values passed to this function indicate the strength of the color applied on them, ranging from 0 (no strength) to 255 (full strength). Example:

```
/* Some one time initialisation code. */
COLOR_MAP global_light_table;
create_light_table(&global_trans_table, my_palette,
                   0, 0, 0, NULL);
...
if (get_color_depth() == 8)
   color_map = &global_light_table;
else
   set_trans_blender(0, 0, 0, 128);

/* Enemies are in shadow unless lit by torch. */
draw_gouraud_sprite(buffer, menacing_spy, x, y,
                    light_strength_on_corner_1,
                    light_strength_on_corner_2,
                    light_strength_on_corner_3,
                    light_strength_on_corner_4);
```

## See Also

***[draw_sprite](https://linux.die.net/man/3/draw_sprite)** (3)* , ***[draw_lit_sprite](https://linux.die.net/man/3/draw_lit_sprite)** (3)* , ***[color_map](https://linux.die.net/man/3/color_map)** (3)* , ***[set_trans_blender](https://linux.die.net/man/3/set_trans_blender)** (3)* , ***[bitmap_mask_color](https://linux.die.net/man/3/bitmap_mask_color)** (3)* , ***[exshade](https://linux.die.net/man/3/exshade)** (3)*

## Referenced By

**[create_blender_table](https://linux.die.net/man/3/create_blender_table)** (3), **[create_color_table](https://linux.die.net/man/3/create_color_table)** (3), **[create_light_table](https://linux.die.net/man/3/create_light_table)** (3), **[create_trans_table](https://linux.die.net/man/3/create_trans_table)** (3)