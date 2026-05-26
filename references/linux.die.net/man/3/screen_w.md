---
title: screen_w(3) - Linux man page
source: "https://linux.die.net/man/3/screen_w"
---

# screen_w(3) - Linux man page

## Name

SCREEN_W, SCREEN_H - Global define to obtain the size of the screen. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**#define SCREEN_W;**

**#define SCREEN_H;**

## Description

Global defines that return the width and height of the screen, or zero if the screen has not been initialised yet. Example:

```
char buf[100];
...
uszprintf(buf, sizeof(buf),
          "The screen size is %d x %d pixels",
          SCREEN_W, SCREEN_H);
```

## See Also

***[screen](https://linux.die.net/man/3/screen)** (3)* , ***[set_gfx_mode](https://linux.die.net/man/3/set_gfx_mode)** (3)* , ***[virtual_w](https://linux.die.net/man/3/virtual_w)** (3)* , ***[virtual_h](https://linux.die.net/man/3/virtual_h)** (3)*

## Referenced By

**[ex3buf](https://linux.die.net/man/3/ex3buf)** (3), **[ex3d](https://linux.die.net/man/3/ex3d)** (3), **[exaccel](https://linux.die.net/man/3/exaccel)** (3), **[exalpha](https://linux.die.net/man/3/exalpha)** (3), **[exbitmap](https://linux.die.net/man/3/exbitmap)** (3), **[exblend](https://linux.die.net/man/3/exblend)** (3), **[excamera](https://linux.die.net/man/3/excamera)** (3), **[excolmap](https://linux.die.net/man/3/excolmap)** (3), **[exconfig](https://linux.die.net/man/3/exconfig)** (3), **[exdbuf](https://linux.die.net/man/3/exdbuf)** (3), **[exflame](https://linux.die.net/man/3/exflame)** (3), **[exflip](https://linux.die.net/man/3/exflip)** (3), **[exfont](https://linux.die.net/man/3/exfont)** (3), **[exhello](https://linux.die.net/man/3/exhello)** (3), **[exjoy](https://linux.die.net/man/3/exjoy)** (3), **[exkeys](https://linux.die.net/man/3/exkeys)** (3), **[exlights](https://linux.die.net/man/3/exlights)** (3), **[exmem](https://linux.die.net/man/3/exmem)** (3), **[exmidi](https://linux.die.net/man/3/exmidi)** (3), **[exmouse](https://linux.die.net/man/3/exmouse)** (3), **[expackf](https://linux.die.net/man/3/expackf)** (3), **[expal](https://linux.die.net/man/3/expal)** (3), **[exsample](https://linux.die.net/man/3/exsample)** (3), **[exscale](https://linux.die.net/man/3/exscale)** (3), **[exscn3d](https://linux.die.net/man/3/exscn3d)** (3), **[exscroll](https://linux.die.net/man/3/exscroll)** (3), **[exshade](https://linux.die.net/man/3/exshade)** (3), **[exspline](https://linux.die.net/man/3/exspline)** (3), **[exsprite](https://linux.die.net/man/3/exsprite)** (3), **[exstars](https://linux.die.net/man/3/exstars)** (3), **[exstream](https://linux.die.net/man/3/exstream)** (3), **[exswitch](https://linux.die.net/man/3/exswitch)** (3), **[exsyscur](https://linux.die.net/man/3/exsyscur)** (3), **[extimer](https://linux.die.net/man/3/extimer)** (3), **[extrans](https://linux.die.net/man/3/extrans)** (3), **[extruec](https://linux.die.net/man/3/extruec)** (3), **[exunicod](https://linux.die.net/man/3/exunicod)** (3), **[exupdate](https://linux.die.net/man/3/exupdate)** (3), **[exxfade](https://linux.die.net/man/3/exxfade)** (3), **[exzbuf](https://linux.die.net/man/3/exzbuf)** (3)