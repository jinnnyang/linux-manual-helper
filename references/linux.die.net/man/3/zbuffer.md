---
title: zbuffer(3) - Linux man page
source: "https://linux.die.net/man/3/zbuffer"
---

# zbuffer(3) - Linux man page

## Name

ZBUFFER - Stores 3d zbuffer information. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**typedef struct BITMAP ZBUFFER**

## Description

Structure used by Allegro's 3d zbuffered rendering functions. You are not supposed to mix ZBUFFER with BITMAP even though it is currently possible to do so. This is just an internal representation, and it may change in the future.

## See Also

***[bitmap](https://linux.die.net/man/3/bitmap)** (3)* , ***[exzbuf](https://linux.die.net/man/3/exzbuf)** (3)*