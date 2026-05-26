---
title: draw_sprite_vh_flip(3) - Linux man pagetemu
source: "https://linux.die.net/man/3/draw_sprite_vh_flip"
---

# draw_sprite_vh_flip(3) - Linux man page

## Name

draw_sprite_v_flip, draw_sprite_h_flip, draw_sprite_vh_flip - Draws the sprite transformed to the destination bitmap. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**void draw_sprite_v_flip(BITMAP *bmp, BITMAP *sprite, int x, int y);**

**void draw_sprite_h_flip(BITMAP *bmp, BITMAP *sprite, int x, int y);**

**void draw_sprite_vh_flip(BITMAP *bmp, BITMAP *sprite, int x, int y);**

## Description

These are like draw_sprite(), but they additionally flip the image vertically, horizontally, or both, respectively. Flipping vertically means that the y-axis is reversed, while flipping horizontally means that the x-axis is reversed, between the source and the destination. This produces exact mirror images, which is not the same as rotating the sprite (and it is a lot faster than the rotation routine). The sprite must be a memory bitmap. Example:

```
if (key[KEY_RIGHT])
   draw_sprite(screen, hero_right, pos_x, pos_y);
else if (key[KEY_LEFT])
   draw_h_sprite(screen, hero_right, pos_x, pos_y);
else
   draw_sprite(screen, hero_idle, pos_x, pos_y);
```

## See Also

***[draw_sprite](https://linux.die.net/man/3/draw_sprite)** (3)* , ***[bitmap_mask_color](https://linux.die.net/man/3/bitmap_mask_color)** (3)* , ***[exsprite](https://linux.die.net/man/3/exsprite)** (3)* '9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEGemHm3hWHnStLDyzmoMq9U&pixel=true) ![https://img.kwcdn.com/product/open/a1116910a2d94d9a84f5398b77e28496-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/a1116910a2d94d9a84f5398b77e28496-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/local-image/s118/21a4885b68/46b114e3-814f-4558-ba66-ab1310a55135_1024x1024.png?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/local-image/s118/21a4885b68/46b114e3-814f-4558-ba66-ab1310a55135_1024x1024.png?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/875a47d7-7ac5-4aad-89d6-c6bc3af112d9.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/875a47d7-7ac5-4aad-89d6-c6bc3af112d9.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/temu-avi/image-crop/845638fd-5cb3-4676-a118-450e5421f1b6.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/temu-avi/image-crop/845638fd-5cb3-4676-a118-450e5421f1b6.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaS8JjOYOpQe_G6mdLqdvE0JZjbWEK_uJsYbFcuIxMe38zWbcf61zTEup0z2Zrcjl1viGiuzp0-MIXR4B8YaX8Kyh8oGnw)