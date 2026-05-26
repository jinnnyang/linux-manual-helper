---
title: matrix_f(3) - Linux man page
source: "https://linux.die.net/man/3/matrix_f"
---

# matrix_f(3) - Linux man page

## Name

MATRIX_f - Floating point matrix structure. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**typedef struct MATRIX_f**

## Description

```
float v[3][3];           - 3x3 scaling and rotation component
float t[3];              - x/y/z translation component
```

Floating point matrix structure. Read chapter "3D math routines" for a description on how to obtain/use this structure.

## See Also

***[matrix](https://linux.die.net/man/3/matrix)** (3)* , ***[excamera](https://linux.die.net/man/3/excamera)** (3)* , ***[exquat](https://linux.die.net/man/3/exquat)** (3)* , ***[exscn3d](https://linux.die.net/man/3/exscn3d)** (3)* , ***[exzbuf](https://linux.die.net/man/3/exzbuf)** (3)*