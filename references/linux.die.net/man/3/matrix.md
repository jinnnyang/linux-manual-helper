---
title: matrix(3) - Linux man page
source: "https://linux.die.net/man/3/matrix"
---

# matrix(3) - Linux man page

## Name

MATRIX - Fixed point matrix structure. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**typedef struct MATRIX**

## Description

```
fixed v[3][3];           - 3x3 scaling and rotation component
fixed t[3];              - x/y/z translation component
```

Fixed point matrix structure. Read chapter "3D math routines" for a description on how to obtain/use this structure.

## See Also

***[matrix_f](https://linux.die.net/man/3/matrix_f)** (3)* , ***[ex12bit](https://linux.die.net/man/3/ex12bit)** (3)* , ***[ex3d](https://linux.die.net/man/3/ex3d)** (3)* , ***[exstars](https://linux.die.net/man/3/exstars)** (3)*