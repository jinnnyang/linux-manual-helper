---
title: clear_zbuffer(3) - Linux man page
source: "https://linux.die.net/man/3/clear_zbuffer"
---

# clear_zbuffer(3) - Linux man page

## Name

clear_zbuffer - Writes a depth value into the given Z-buffer. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**void clear_zbuffer(ZBUFFER *zbuf, float z);**

## Description

Writes z into the given Z-buffer (0 means far away). This function should be used to initialize the Z-buffer before each frame. Actually, low-level routines compare depth of the current pixel with 1/z: for example, if you want to clip polygons farther than 10, you must call clear_zbuffer(zbuf, 0.1).

## See Also

***[create_zbuffer](https://linux.die.net/man/3/create_zbuffer)** (3)* , ***[set_zbuffer](https://linux.die.net/man/3/set_zbuffer)** (3)* , ***[destroy_zbuffer](https://linux.die.net/man/3/destroy_zbuffer)** (3)* , ***[exzbuf](https://linux.die.net/man/3/exzbuf)** (3)*