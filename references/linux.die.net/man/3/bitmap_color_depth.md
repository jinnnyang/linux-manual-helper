---
title: bitmap_color_depth(3) - Linux man page
source: "https://linux.die.net/man/3/bitmap_color_depth"
---

# bitmap_color_depth(3) - Linux man page

## Name

bitmap_color_depth - Returns the color depth of the specified bitmap. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**int bitmap_color_depth(BITMAP *bmp);**

## Description

Returns the color depth of the specified bitmap (8, 15, 16, 24, or 32). Example:

```
switch (bitmap_color_depth(screen)) {
   case 8:
      /* Access screen using optimized 8-bit code. */
      break;
   default:
      /* Use generic slow functions. */
      break;
}
```

## See Also

***[set_color_depth](https://linux.die.net/man/3/set_color_depth)** (3)* , ***[bitmap_mask_color](https://linux.die.net/man/3/bitmap_mask_color)** (3)* , ***[ex3d](https://linux.die.net/man/3/ex3d)** (3)* , ***[exlights](https://linux.die.net/man/3/exlights)** (3)* , ***[exscn3d](https://linux.die.net/man/3/exscn3d)** (3)* , ***[exswitch](https://linux.die.net/man/3/exswitch)** (3)* , ***[extrans](https://linux.die.net/man/3/extrans)** (3)* , ***[exupdate](https://linux.die.net/man/3/exupdate)** (3)* , ***[exzbuf](https://linux.die.net/man/3/exzbuf)** (3)*

## Referenced By

**[bitmap](https://linux.die.net/man/3/bitmap)** (3), **[get_color_depth](https://linux.die.net/man/3/get_color_depth)** (3)