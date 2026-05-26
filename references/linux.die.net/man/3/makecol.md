---
title: makecol(3) - Linux man page
source: "https://linux.die.net/man/3/makecol"
---

# makecol(3) - Linux man page

## Name

makecol - Converts an RGB value into the current pixel format. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**int makecol(int r, int g, int b);**

## Description

Converts colors from a hardware independent format (red, green, and blue values ranging 0-255) to the pixel format required by the current video mode, calling the preceding 8, 15, 16, 24, or 32-bit makecol functions as appropriate. Example:

```
/* Regardless of color depth, this will look green. */
int green_color = makecol(0, 255, 0);
```

## Return Value

Returns the requested RGB triplet in the current color depth.

## See Also

***[makeacol](https://linux.die.net/man/3/makeacol)** (3)* , ***[makecol8](https://linux.die.net/man/3/makecol8)** (3)* , ***[makecol_depth](https://linux.die.net/man/3/makecol_depth)** (3)* , ***[makecol15_dither](https://linux.die.net/man/3/makecol15_dither)** (3)* , ***[rgb_map](https://linux.die.net/man/3/rgb_map)** (3)* , ***[set_color_depth](https://linux.die.net/man/3/set_color_depth)** (3)*

## Referenced By

**[_putpixel](https://linux.die.net/man/3/_putpixel)** (3), **[arc](https://linux.die.net/man/3/arc)** (3), **[circle](https://linux.die.net/man/3/circle)** (3), **[circlefill](https://linux.die.net/man/3/circlefill)** (3), **[clear_to_color](https://linux.die.net/man/3/clear_to_color)** (3), **[ellipse](https://linux.die.net/man/3/ellipse)** (3), **[ellipsefill](https://linux.die.net/man/3/ellipsefill)** (3), **[ex12bit](https://linux.die.net/man/3/ex12bit)** (3), **[exalpha](https://linux.die.net/man/3/exalpha)** (3), **[exblend](https://linux.die.net/man/3/exblend)** (3), **[excamera](https://linux.die.net/man/3/excamera)** (3), **[excolmap](https://linux.die.net/man/3/excolmap)** (3), **[exconfig](https://linux.die.net/man/3/exconfig)** (3), **[excustom](https://linux.die.net/man/3/excustom)** (3), **[exdata](https://linux.die.net/man/3/exdata)** (3), **[exdbuf](https://linux.die.net/man/3/exdbuf)** (3), **[exexedat](https://linux.die.net/man/3/exexedat)** (3), **[exflame](https://linux.die.net/man/3/exflame)** (3), **[exflip](https://linux.die.net/man/3/exflip)** (3), **[exfont](https://linux.die.net/man/3/exfont)** (3), **[exgui](https://linux.die.net/man/3/exgui)** (3), **[exhello](https://linux.die.net/man/3/exhello)** (3), **[exkeys](https://linux.die.net/man/3/exkeys)** (3), **[exlights](https://linux.die.net/man/3/exlights)** (3), **[exmidi](https://linux.die.net/man/3/exmidi)** (3), **[exmouse](https://linux.die.net/man/3/exmouse)** (3), **[expat](https://linux.die.net/man/3/expat)** (3), **[exrgbhsv](https://linux.die.net/man/3/exrgbhsv)** (3), **[exsample](https://linux.die.net/man/3/exsample)** (3), **[exspline](https://linux.die.net/man/3/exspline)** (3), **[exsprite](https://linux.die.net/man/3/exsprite)** (3), **[exstream](https://linux.die.net/man/3/exstream)** (3), **[exswitch](https://linux.die.net/man/3/exswitch)** (3), **[exsyscur](https://linux.die.net/man/3/exsyscur)** (3), **[extimer](https://linux.die.net/man/3/extimer)** (3), **[extruec](https://linux.die.net/man/3/extruec)** (3), **[exupdate](https://linux.die.net/man/3/exupdate)** (3), **[fastline](https://linux.die.net/man/3/fastline)** (3), **[floodfill](https://linux.die.net/man/3/floodfill)** (3), **[getr](https://linux.die.net/man/3/getr)** (3), **[getr8](https://linux.die.net/man/3/getr8)** (3), **[getr_depth](https://linux.die.net/man/3/getr_depth)** (3), **[hline](https://linux.die.net/man/3/hline)** (3), **[line](https://linux.die.net/man/3/line)** (3), **[mask_color_8](https://linux.die.net/man/3/mask_color_8)** (3), **[palette_color](https://linux.die.net/man/3/palette_color)** (3), **[polygon](https://linux.die.net/man/3/polygon)** (3), **[polytype_gcol](https://linux.die.net/man/3/polytype_gcol)** (3), **[putpixel](https://linux.die.net/man/3/putpixel)** (3), **[rect](https://linux.die.net/man/3/rect)** (3), **[rectfill](https://linux.die.net/man/3/rectfill)** (3), **[spline](https://linux.die.net/man/3/spline)** (3), **[triangle](https://linux.die.net/man/3/triangle)** (3), **[vline](https://linux.die.net/man/3/vline)** (3)