---
title: v3d_f(3) - Linux man page
source: "https://linux.die.net/man/3/v3d_f"
---

# v3d_f(3) - Linux man page

## Name

V3D_f - Floating point vertex structure used by 3d functions. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**typedef struct V3D_f**

## Description

```
float x, y, z;       - position
float u, v;          - texture map coordinates
int c;               - color
```

Like V3D but using float values instead of fixed ones. Read the description of polygon3d_f() for a description on how to obtain/use this structure.

## See Also

***[v3d](https://linux.die.net/man/3/v3d)** (3)* , ***[polygon3d_f](https://linux.die.net/man/3/polygon3d_f)** (3)* , ***[excamera](https://linux.die.net/man/3/excamera)** (3)* , ***[exscn3d](https://linux.die.net/man/3/exscn3d)** (3)* , ***[exzbuf](https://linux.die.net/man/3/exzbuf)** (3)*