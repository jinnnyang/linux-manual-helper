---
title: draw_sprite(3) - Linux man pagetemu
source: "https://linux.die.net/man/3/draw_sprite"
---

# draw_sprite(3) - Linux man page

## Name

draw_sprite - Draws a copy of the sprite onto the destination bitmap. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**void draw_sprite(BITMAP *bmp, BITMAP *sprite, int x, int y);**

## Description

Draws a copy of the sprite bitmap onto the destination bitmap at the specified position. This is almost the same as blit(sprite, bmp, 0, 0, x, y, sprite->w, sprite->h), but it uses a masked drawing mode where transparent pixels are skipped, so the background image will show through the masked parts of the sprite. Transparent pixels are marked by a zero in 256-color modes or bright pink for truecolor data (maximum red and blue, zero green). Example:

```
BITMAP *spaceship;
...
draw_sprite(screen, spaceship, x, y);
```

If the GFX_HW_VRAM_BLIT_MASKED bit in the gfx_capabilities flag is set, the current driver supports hardware accelerated sprite drawing when the source image is a video memory bitmap or a sub-bitmap of the screen. This is extremely fast, so when this flag is set it may be worth storing some of your more frequently used sprites in an offscreen portion of the video memory.

Warning: if the hardware acceleration flag is not set, draw_sprite() will not work correctly when used with a sprite image in system or video memory so the latter must be a memory bitmap.

Although generally not supporting graphics of mixed color depths, as a special case this function can be used to draw 256-color source images onto truecolor destination bitmaps, so you can use palette effects on specific sprites within a truecolor program.

## See Also

***[draw_sprite_v_flip](https://linux.die.net/man/3/draw_sprite_v_flip)** (3)* , ***[draw_trans_sprite](https://linux.die.net/man/3/draw_trans_sprite)** (3)* , ***[draw_lit_sprite](https://linux.die.net/man/3/draw_lit_sprite)** (3)* , ***[draw_gouraud_sprite](https://linux.die.net/man/3/draw_gouraud_sprite)** (3)* , ***[stretch_sprite](https://linux.die.net/man/3/stretch_sprite)** (3)* , ***[rotate_sprite](https://linux.die.net/man/3/rotate_sprite)** (3)* , ***[draw_character_ex](https://linux.die.net/man/3/draw_character_ex)** (3)* , ***[draw_rle_sprite](https://linux.die.net/man/3/draw_rle_sprite)** (3)* , ***[draw_compiled_sprite](https://linux.die.net/man/3/draw_compiled_sprite)** (3)* , ***[masked_blit](https://linux.die.net/man/3/masked_blit)** (3)* , ***[blit](https://linux.die.net/man/3/blit)** (3)* , ***[bitmap_mask_color](https://linux.die.net/man/3/bitmap_mask_color)** (3)* , ***[exsprite](https://linux.die.net/man/3/exsprite)** (3)*

## Referenced By

**[draw_sprite_vh_flip](https://linux.die.net/man/3/draw_sprite_vh_flip)** (3), **[mask_color_8](https://linux.die.net/man/3/mask_color_8)** (3) '9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEGemHm3hWHnStLDyzmoMq9U&pixel=true) ![https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/e4ddd49a8ba64f0cbe7648bc8fe04bfc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/e4ddd49a8ba64f0cbe7648bc8fe04bfc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/fb913d9b26fa571c527fce416c2e72fc.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/fb913d9b26fa571c527fce416c2e72fc.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/469a315ffbe74599974f3c4bef31e538-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/469a315ffbe74599974f3c4bef31e538-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQBDfsBbBetY8il6UqgvKhJubRIdL-Zf66FmxJGuXN5MJ3VorQaEfqALciU_GyKS5fmayNlsx1Icr-UG89iupVKaJiV9w)