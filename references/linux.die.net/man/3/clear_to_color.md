---
title: clear_to_color(3) - Linux man page
source: "https://linux.die.net/man/3/clear_to_color"
---

# clear_to_color(3) - Linux man page

## Name

clear_to_color - Clears the bitmap to the specified color. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**void clear_to_color(BITMAP *bitmap, int color);**

## Description

Clears the bitmap to the specified color. Example:

```
/* Clear the screen to red. */
clear_to_color(bmp, makecol(255, 0, 0));
```

## See Also

***[clear_bitmap](https://linux.die.net/man/3/clear_bitmap)** (3)* , ***[makecol](https://linux.die.net/man/3/makecol)** (3)*

## Referenced By

**[create_bitmap](https://linux.die.net/man/3/create_bitmap)** (3), **[create_bitmap_ex](https://linux.die.net/man/3/create_bitmap_ex)** (3), **[create_sub_bitmap](https://linux.die.net/man/3/create_sub_bitmap)** (3), **[create_system_bitmap](https://linux.die.net/man/3/create_system_bitmap)** (3), **[create_video_bitmap](https://linux.die.net/man/3/create_video_bitmap)** (3), **[ex12bit](https://linux.die.net/man/3/ex12bit)** (3), **[ex3d](https://linux.die.net/man/3/ex3d)** (3), **[excamera](https://linux.die.net/man/3/excamera)** (3), **[excustom](https://linux.die.net/man/3/excustom)** (3), **[exdbuf](https://linux.die.net/man/3/exdbuf)** (3), **[exflip](https://linux.die.net/man/3/exflip)** (3), **[exfont](https://linux.die.net/man/3/exfont)** (3), **[exhello](https://linux.die.net/man/3/exhello)** (3), **[exkeys](https://linux.die.net/man/3/exkeys)** (3), **[exmidi](https://linux.die.net/man/3/exmidi)** (3), **[exmouse](https://linux.die.net/man/3/exmouse)** (3), **[expat](https://linux.die.net/man/3/expat)** (3), **[exquat](https://linux.die.net/man/3/exquat)** (3), **[exrgbhsv](https://linux.die.net/man/3/exrgbhsv)** (3), **[exsample](https://linux.die.net/man/3/exsample)** (3), **[exspline](https://linux.die.net/man/3/exspline)** (3), **[exstream](https://linux.die.net/man/3/exstream)** (3), **[exswitch](https://linux.die.net/man/3/exswitch)** (3), **[exsyscur](https://linux.die.net/man/3/exsyscur)** (3), **[extimer](https://linux.die.net/man/3/extimer)** (3), **[extruec](https://linux.die.net/man/3/extruec)** (3), **[exunicod](https://linux.die.net/man/3/exunicod)** (3)