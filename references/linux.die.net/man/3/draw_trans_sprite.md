---
title: draw_trans_sprite(3) - Linux man pagetemu
source: "https://linux.die.net/man/3/draw_trans_sprite"
---

# draw_trans_sprite(3) - Linux man page

## Name

draw_trans_sprite - Draws a sprite blending it with the destination. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**void draw_trans_sprite(BITMAP *bmp, BITMAP *sprite, int x, int y);**

## Description

Uses the global color_map table or truecolor blender functions to overlay the sprite on top of the existing image. This must only be used after you have set up the color mapping table (for 256-color modes) or blender functions (for truecolor modes). Because it involves reading as well as writing the bitmap memory, translucent drawing is very slow if you draw directly to video RAM, so wherever possible you should use a memory bitmap instead. Example:

```
/* Some one time initialisation code. */
COLOR_MAP global_trans_table;
create_trans_table(&global_trans_table, my_palette,
                   128, 128, 128, NULL);
...
if (get_color_depth() == 8)
   color_map = &global_trans_table;
else
   set_trans_blender(128, 128, 128, 128);

draw_trans_sprite(buffer, ghost_sprite, x, y);
```

The bitmap and sprite must normally be in the same color depth, but as a special case you can draw 32 bit RGBA format sprites onto any hicolor or truecolor bitmap, as long as you call set_alpha_blender() first, and you can draw 8-bit alpha images onto a 32-bit RGBA destination, as long as you call set_write_alpha_blender() first. As draw_sprite() this function skips transparent pixels, except if the source sprite is an 8-bit image; if this is the case, you should pay attention to properly set up your color map table for index 0.

## See Also

***[draw_sprite](https://linux.die.net/man/3/draw_sprite)** (3)* , ***[draw_lit_sprite](https://linux.die.net/man/3/draw_lit_sprite)** (3)* , ***[draw_trans_rle_sprite](https://linux.die.net/man/3/draw_trans_rle_sprite)** (3)* , ***[color_map](https://linux.die.net/man/3/color_map)** (3)* , ***[set_trans_blender](https://linux.die.net/man/3/set_trans_blender)** (3)* , ***[set_alpha_blender](https://linux.die.net/man/3/set_alpha_blender)** (3)* , ***[set_write_alpha_blender](https://linux.die.net/man/3/set_write_alpha_blender)** (3)* , ***[bitmap_mask_color](https://linux.die.net/man/3/bitmap_mask_color)** (3)* , ***[exalpha](https://linux.die.net/man/3/exalpha)** (3)* , ***[exblend](https://linux.die.net/man/3/exblend)** (3)* , ***[exlights](https://linux.die.net/man/3/exlights)** (3)* , ***[extrans](https://linux.die.net/man/3/extrans)** (3)* , ***[exxfade](https://linux.die.net/man/3/exxfade)** (3)*

## Referenced By

**[create_blender_table](https://linux.die.net/man/3/create_blender_table)** (3), **[create_color_table](https://linux.die.net/man/3/create_color_table)** (3), **[create_light_table](https://linux.die.net/man/3/create_light_table)** (3), **[create_trans_table](https://linux.die.net/man/3/create_trans_table)** (3), **[make_trans_font](https://linux.die.net/man/3/make_trans_font)** (3), **[set_blender_mode](https://linux.die.net/man/3/set_blender_mode)** (3) '9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEPqNksWlP28O5J3M_madwNE&pixel=true) ![https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/e4ddd49a8ba64f0cbe7648bc8fe04bfc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/e4ddd49a8ba64f0cbe7648bc8fe04bfc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/469a315ffbe74599974f3c4bef31e538-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/469a315ffbe74599974f3c4bef31e538-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQXyAtG9tVeB8TlRF0t5g8vzgetTtTClPJCScVubZ_glUlmlhIkIKFOo85n-NFJyX2FCWAFPbAbxvOsoRYWMQhHj873XA)