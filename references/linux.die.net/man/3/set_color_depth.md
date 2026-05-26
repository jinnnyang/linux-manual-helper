---
title: set_color_depth(3) - Linux man page
source: "https://linux.die.net/man/3/set_color_depth"
---

# set_color_depth(3) - Linux man page

## Name

set_color_depth - Sets the global pixel color depth. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**void set_color_depth(int depth);**

## Description

Sets the pixel format to be used by subsequent calls to set_gfx_mode() and create_bitmap(). Valid depths are 8 (the default), 15, 16, 24, and 32 bits. Example:

```
set_color_depth (32);
if (set_gfx_mode(GFX_AUTODETECT, 640, 480, 0, 0) != 0) {
   abort_on_error("Couldn't set a 32 bit color resolution");
}
```

Note that the screen color depth won't change until the next successful call to set_gfx_mode().

## See Also

***[get_color_depth](https://linux.die.net/man/3/get_color_depth)** (3)* , ***[set_gfx_mode](https://linux.die.net/man/3/set_gfx_mode)** (3)* , ***[set_color_conversion](https://linux.die.net/man/3/set_color_conversion)** (3)* , ***[makecol](https://linux.die.net/man/3/makecol)** (3)* , ***[getr](https://linux.die.net/man/3/getr)** (3)* , ***[desktop_color_depth](https://linux.die.net/man/3/desktop_color_depth)** (3)*

## Referenced By

**[bitmap_color_depth](https://linux.die.net/man/3/bitmap_color_depth)** (3), **[bitmap_mask_color](https://linux.die.net/man/3/bitmap_mask_color)** (3), **[create_bitmap](https://linux.die.net/man/3/create_bitmap)** (3), **[destroy_gfx_mode_list](https://linux.die.net/man/3/destroy_gfx_mode_list)** (3), **[ex3d](https://linux.die.net/man/3/ex3d)** (3), **[exalpha](https://linux.die.net/man/3/exalpha)** (3), **[exblend](https://linux.die.net/man/3/exblend)** (3), **[exconfig](https://linux.die.net/man/3/exconfig)** (3), **[exlights](https://linux.die.net/man/3/exlights)** (3), **[expackf](https://linux.die.net/man/3/expackf)** (3), **[exrgbhsv](https://linux.die.net/man/3/exrgbhsv)** (3), **[exscn3d](https://linux.die.net/man/3/exscn3d)** (3), **[exswitch](https://linux.die.net/man/3/exswitch)** (3), **[extruec](https://linux.die.net/man/3/extruec)** (3), **[exupdate](https://linux.die.net/man/3/exupdate)** (3), **[exxfade](https://linux.die.net/man/3/exxfade)** (3), **[exzbuf](https://linux.die.net/man/3/exzbuf)** (3), **[generate_332_palette](https://linux.die.net/man/3/generate_332_palette)** (3), **[generate_optimized_palette](https://linux.die.net/man/3/generate_optimized_palette)** (3), **[get_gfx_mode_list](https://linux.die.net/man/3/get_gfx_mode_list)** (3), **[getr8](https://linux.die.net/man/3/getr8)** (3), **[getr_depth](https://linux.die.net/man/3/getr_depth)** (3), **[gfx_mode_select_ex](https://linux.die.net/man/3/gfx_mode_select_ex)** (3), **[gfx_mode_select_filter](https://linux.die.net/man/3/gfx_mode_select_filter)** (3), **[load_bitmap](https://linux.die.net/man/3/load_bitmap)** (3), **[load_bitmap_font](https://linux.die.net/man/3/load_bitmap_font)** (3), **[makecol8](https://linux.die.net/man/3/makecol8)** (3), **[makecol_depth](https://linux.die.net/man/3/makecol_depth)** (3), **[palette_color](https://linux.die.net/man/3/palette_color)** (3)