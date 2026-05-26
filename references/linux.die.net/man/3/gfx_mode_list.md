---
title: gfx_mode_list(3) - Linux man page
source: "https://linux.die.net/man/3/gfx_mode_list"
---

# gfx_mode_list(3) - Linux man page

## Name

GFX_MODE_LIST - Stores an array of GFX_MODE structures. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**typedef struct GFX_MODE_LIST**

## Description

```
int num_modes;
GFX_MODE *mode;
```

Structure returned by get_gfx_mode_list, which contains an array of GFX_MODE structures.

## See Also

***[gfx_mode](https://linux.die.net/man/3/gfx_mode)** (3)* , ***[get_gfx_mode_list](https://linux.die.net/man/3/get_gfx_mode_list)** (3)*