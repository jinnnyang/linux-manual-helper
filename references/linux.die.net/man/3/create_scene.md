---
title: create_scene(3) - Linux man page
source: "https://linux.die.net/man/3/create_scene"
---

# create_scene(3) - Linux man page

## Name

create_scene - Allocates memory for a 3d scene. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**int create_scene(int nedge, int npoly);**

## Description

Allocates memory for a scene, 'nedge' and 'npoly' are your estimates of how many edges and how many polygons you will render (you cannot get over the limit specified here). If you use same values in succesive calls, the space will be reused (no new malloc()).

The memory allocated is a little less than 150 * (nedge + npoly) bytes.

## Return Value

Returns zero on success, or a negative number if allocations fail.

## See Also

***[scene_polygon3d](https://linux.die.net/man/3/scene_polygon3d)** (3)* , ***[render_scene](https://linux.die.net/man/3/render_scene)** (3)* , ***[clear_scene](https://linux.die.net/man/3/clear_scene)** (3)* , ***[destroy_scene](https://linux.die.net/man/3/destroy_scene)** (3)* , ***[scene_gap](https://linux.die.net/man/3/scene_gap)** (3)* , ***[create_zbuffer](https://linux.die.net/man/3/create_zbuffer)** (3)* , ***[exscn3d](https://linux.die.net/man/3/exscn3d)** (3)*