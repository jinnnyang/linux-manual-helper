---
title: set_zbuffer(3) - Linux man page
source: "https://linux.die.net/man/3/set_zbuffer"
---

# set_zbuffer(3) - Linux man page

## Name

set_zbuffer - Makes the given Z-buffer the active one. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**void set_zbuffer(ZBUFFER *zbuf);**

## Description

Makes the given Z-buffer be the active one. This should have been previously created with create_zbuffer().

## See Also

***[create_zbuffer](https://linux.die.net/man/3/create_zbuffer)** (3)* , ***[clear_zbuffer](https://linux.die.net/man/3/clear_zbuffer)** (3)* , ***[destroy_zbuffer](https://linux.die.net/man/3/destroy_zbuffer)** (3)* , ***[exzbuf](https://linux.die.net/man/3/exzbuf)** (3)*