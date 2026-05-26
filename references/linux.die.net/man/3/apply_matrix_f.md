---
title: apply_matrix_f(3) - Linux man page
source: "https://linux.die.net/man/3/apply_matrix_f"
---

# apply_matrix_f(3) - Linux man page

## Name

apply_matrix, apply_matrix_f - Multiplies a point by a transformation matrix. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**void apply_matrix(const MATRIX *m, fixed x, y, z, *xout, *yout, *zout);**

**void apply_matrix_f(const MATRIX_f *m, float x, y, z, *xout, *yout, *zout);**

## Description

Multiplies the point (x, y, z) by the transformation matrix m, storing the result in (*xout, *yout, *zout).

## See Also

***[matrix_mul](https://linux.die.net/man/3/matrix_mul)** (3)* , ***[ex12bit](https://linux.die.net/man/3/ex12bit)** (3)* , ***[ex3d](https://linux.die.net/man/3/ex3d)** (3)* , ***[exstars](https://linux.die.net/man/3/exstars)** (3)*

## Referenced By

**[excamera](https://linux.die.net/man/3/excamera)** (3), **[exquat](https://linux.die.net/man/3/exquat)** (3), **[exscn3d](https://linux.die.net/man/3/exscn3d)** (3), **[exzbuf](https://linux.die.net/man/3/exzbuf)** (3)