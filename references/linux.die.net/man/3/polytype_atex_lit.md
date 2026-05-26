---
title: polytype_atex_lit(3) - Linux man page
source: "https://linux.die.net/man/3/polytype_atex_lit"
---

# polytype_atex_lit(3) - Linux man page

## Name

POLYTYPE_ATEX_LIT, POLYTYPE_PTEX_LIT - Polygon rendering mode type Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**#define POLYTYPE_ATEX_LIT**

**#define POLYTYPE_PTEX_LIT**

## Description

Like POLYTYPE_ATEX and POLYTYPE_PTEX, but the global color_map table (for 256-color modes) or blender function (for non-MMX truecolor modes) is used to blend the texture with a light level taken from the 'c' value in the vertex structure. This must only be used after you have set up the color mapping table or blender functions!

## See Also

***[polygon3d](https://linux.die.net/man/3/polygon3d)** (3)* , ***[polytype_atex](https://linux.die.net/man/3/polytype_atex)** (3)* , ***[polytype_ptex](https://linux.die.net/man/3/polytype_ptex)** (3)* , ***[color_map](https://linux.die.net/man/3/color_map)** (3)* , ***[ex3d](https://linux.die.net/man/3/ex3d)** (3)*

## Referenced By

**[polytype_ptex_mask_lit](https://linux.die.net/man/3/polytype_ptex_mask_lit)** (3)