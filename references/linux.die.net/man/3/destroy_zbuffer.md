---
title: destroy_zbuffer(3) - Linux man page
source: "https://linux.die.net/man/3/destroy_zbuffer"
---

# destroy_zbuffer(3) - Linux man page

## Name

destroy_zbuffer - Destroys a Z-buffer. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**void destroy_zbuffer(ZBUFFER *zbuf);**

## Description

Destroys the Z-buffer when you are finished with it. Use this to avoid memory leaks in your program.

## See Also

***[create_zbuffer](https://linux.die.net/man/3/create_zbuffer)** (3)* , ***[set_zbuffer](https://linux.die.net/man/3/set_zbuffer)** (3)* , ***[clear_zbuffer](https://linux.die.net/man/3/clear_zbuffer)** (3)* , ***[exzbuf](https://linux.die.net/man/3/exzbuf)** (3)*

## Referenced By

**[create_sub_zbuffer](https://linux.die.net/man/3/create_sub_zbuffer)** (3)