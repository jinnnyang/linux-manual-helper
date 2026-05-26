---
title: rgb_map(3) - Linux man page
source: "https://linux.die.net/man/3/rgb_map"
---

# rgb_map(3) - Linux man page

## Name

rgb_map - Look up table to speed up reducing RGB values to palette colors. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**extern RGB_MAP *rgb_map;**

## Description

To speed up reducing RGB values to 8-bit paletted colors, Allegro uses a 32k lookup table (5 bits for each color component). You must set up this table before using the gouraud shading routines, and if present the table will also vastly accelerate the makecol8() and some create_*_table() functions. RGB tables can be precalculated with the rgbmap utility, or generated at runtime with create_rgb_table().

## See Also

***[create_rgb_table](https://linux.die.net/man/3/create_rgb_table)** (3)* , ***[makecol8](https://linux.die.net/man/3/makecol8)** (3)* , ***[create_trans_table](https://linux.die.net/man/3/create_trans_table)** (3)* , ***[create_light_table](https://linux.die.net/man/3/create_light_table)** (3)* , ***[create_color_table](https://linux.die.net/man/3/create_color_table)** (3)* , ***[ex3d](https://linux.die.net/man/3/ex3d)** (3)* , ***[excolmap](https://linux.die.net/man/3/excolmap)** (3)* , ***[exrgbhsv](https://linux.die.net/man/3/exrgbhsv)** (3)* , ***[exshade](https://linux.die.net/man/3/exshade)** (3)* , ***[extrans](https://linux.die.net/man/3/extrans)** (3)*

## Referenced By

**[makecol](https://linux.die.net/man/3/makecol)** (3), **[makecol_depth](https://linux.die.net/man/3/makecol_depth)** (3), **[polytype_grgb](https://linux.die.net/man/3/polytype_grgb)** (3)