---
title: create_zbuffer(3) - Linux man page
source: "https://linux.die.net/man/3/create_zbuffer"
---

# create_zbuffer(3) - Linux man page

## Name

create_zbuffer - Creates a Z-buffer for a bitmap. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**ZBUFFER *create_zbuffer(BITMAP *bmp);**

## Description

Creates a Z-buffer using the size of the BITMAP you are planning to draw on. Several Z-buffers can be defined but only one can be used at the same time, so you must call set_zbuffer() to make this Z-buffer active.

## Return Value

Returns the pointer to the ZBUFFER or NULL if there was an error. Remember to destroy the ZBUFFER once you are done with it, to avoid having memory leaks.

## See Also

***[create_sub_zbuffer](https://linux.die.net/man/3/create_sub_zbuffer)** (3)* , ***[set_zbuffer](https://linux.die.net/man/3/set_zbuffer)** (3)* , ***[clear_zbuffer](https://linux.die.net/man/3/clear_zbuffer)** (3)* , ***[destroy_zbuffer](https://linux.die.net/man/3/destroy_zbuffer)** (3)* , ***[exzbuf](https://linux.die.net/man/3/exzbuf)** (3)*

## Referenced By

**[create_scene](https://linux.die.net/man/3/create_scene)** (3)