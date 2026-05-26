---
title: v3d(3) - Linux man page
source: "https://linux.die.net/man/3/v3d"
---

# v3d(3) - Linux man page

## Name

V3D - Fixed point vertex structure used by 3d functions. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**typedef struct V3D**

## Description

```
fixed x, y, z;       - position
fixed u, v;          - texture map coordinates
int c;               - color
```

A vertex structure used by polygon3d and other polygon rendering functions. Read the description of polygon3d() for a description on how to obtain/use this structure.

## See Also

***[v3d_f](https://linux.die.net/man/3/v3d_f)** (3)* , ***[polygon3d](https://linux.die.net/man/3/polygon3d)** (3)* , ***[ex3d](https://linux.die.net/man/3/ex3d)** (3)*