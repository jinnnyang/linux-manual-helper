---
title: create_bitmap(3) - Linux man page
source: "https://linux.die.net/man/3/create_bitmap"
---

# create_bitmap(3) - Linux man page

## Name

create_bitmap - Creates a memory bitmap. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**BITMAP *create_bitmap(int width, int height);**

## Description

Creates a memory bitmap sized width by height. The bitmap will have clipping turned on, and the clipping rectangle set to the full size of the bitmap. The image memory will not be cleared, so it will probably contain garbage: you should clear the bitmap before using it. This routine always uses the global pixel format, as specified by calling set_color_depth(). The minimum height of the BITMAP must be 1 and width can't be negative. Example:

```
/* Create a 10 pixel tall bitmap, as wide as the screen. */
BITMAP *bmp = create_bitmap(SCREEN_W, 10);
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

***[create_bitmap_ex](https://linux.die.net/man/3/create_bitmap_ex)** (3)* , ***[create_sub_bitmap](https://linux.die.net/man/3/create_sub_bitmap)** (3)* , ***[create_video_bitmap](https://linux.die.net/man/3/create_video_bitmap)** (3)* , ***[create_system_bitmap](https://linux.die.net/man/3/create_system_bitmap)** (3)* , ***[destroy_bitmap](https://linux.die.net/man/3/destroy_bitmap)** (3)* , ***[set_color_depth](https://linux.die.net/man/3/set_color_depth)** (3)* , ***[is_memory_bitmap](https://linux.die.net/man/3/is_memory_bitmap)** (3)* , ***[clear_bitmap](https://linux.die.net/man/3/clear_bitmap)** (3)* , ***[clear_to_color](https://linux.die.net/man/3/clear_to_color)** (3)*

## Referenced By

**[bitmap](https://linux.die.net/man/3/bitmap)** (3), **[ex12bit](https://linux.die.net/man/3/ex12bit)** (3), **[ex3d](https://linux.die.net/man/3/ex3d)** (3), **[exalpha](https://linux.die.net/man/3/exalpha)** (3), **[exblend](https://linux.die.net/man/3/exblend)** (3), **[excamera](https://linux.die.net/man/3/excamera)** (3), **[excolmap](https://linux.die.net/man/3/excolmap)** (3), **[excustom](https://linux.die.net/man/3/excustom)** (3), **[exdbuf](https://linux.die.net/man/3/exdbuf)** (3), **[exflip](https://linux.die.net/man/3/exflip)** (3), **[exjoy](https://linux.die.net/man/3/exjoy)** (3), **[exmem](https://linux.die.net/man/3/exmem)** (3), **[exmouse](https://linux.die.net/man/3/exmouse)** (3), **[expat](https://linux.die.net/man/3/expat)** (3), **[exquat](https://linux.die.net/man/3/exquat)** (3), **[exscn3d](https://linux.die.net/man/3/exscn3d)** (3), **[exshade](https://linux.die.net/man/3/exshade)** (3), **[exsprite](https://linux.die.net/man/3/exsprite)** (3), **[exstars](https://linux.die.net/man/3/exstars)** (3), **[extrans](https://linux.die.net/man/3/extrans)** (3), **[exunicod](https://linux.die.net/man/3/exunicod)** (3), **[exupdate](https://linux.die.net/man/3/exupdate)** (3), **[exxfade](https://linux.die.net/man/3/exxfade)** (3), **[exzbuf](https://linux.die.net/man/3/exzbuf)** (3)