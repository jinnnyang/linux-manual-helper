---
title: create_bitmap_ex(3) - Linux man pagetemu
source: "https://linux.die.net/man/3/create_bitmap_ex"
---

# create_bitmap_ex(3) - Linux man page

## Name

create_bitmap_ex - Creates a memory bitmap specifying color depth. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**BITMAP *create_bitmap_ex(int color_depth, int width, int height);**

## Description

Creates a bitmap in a specific color depth (8, 15, 16, 24 or 32 bits per pixel). Example:

```
/* Create screen sized bitmap in 32 bits per pixel. /*
BITMAP *bmp = create_bitmap_ex(32, SCREEN_W, SCREEN_H);
if (!bmp)
   abort_on_error("Couldn't create bitmap!");
/* Use the bitmap. */
...
/* Destroy it when we don't need it any more. */
destroy_bitmap(bmp);
```

## Return Value

Returns a pointer to the created bitmap, or NULL if the bitmap could not be created. Remember to free this bitmap later to avoid memory leaks.

## See Also

***[create_bitmap](https://linux.die.net/man/3/create_bitmap)** (3)* , ***[create_sub_bitmap](https://linux.die.net/man/3/create_sub_bitmap)** (3)* , ***[create_video_bitmap](https://linux.die.net/man/3/create_video_bitmap)** (3)* , ***[create_system_bitmap](https://linux.die.net/man/3/create_system_bitmap)** (3)* , ***[destroy_bitmap](https://linux.die.net/man/3/destroy_bitmap)** (3)* , ***[is_memory_bitmap](https://linux.die.net/man/3/is_memory_bitmap)** (3)* , ***[clear_bitmap](https://linux.die.net/man/3/clear_bitmap)** (3)* , ***[clear_to_color](https://linux.die.net/man/3/clear_to_color)** (3)* , ***[ex12bit](https://linux.die.net/man/3/ex12bit)** (3)* , ***[exlights](https://linux.die.net/man/3/exlights)** (3)* , ***[exrgbhsv](https://linux.die.net/man/3/exrgbhsv)** (3)* , ***[extrans](https://linux.die.net/man/3/extrans)** (3)* '9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESELda_PixMqK_HMxp8qTMDjQ&pixel=true) ![https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/2024-09-03/1725348962877-3088dcfb607b475d8545c52166d6e058-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/2024-09-03/1725348962877-3088dcfb607b475d8545c52166d6e058-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/fb913d9b26fa571c527fce416c2e72fc.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/fb913d9b26fa571c527fce416c2e72fc.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)