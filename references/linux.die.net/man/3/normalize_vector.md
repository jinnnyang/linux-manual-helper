---
title: normalize_vector(3) - Linux man page
source: "https://linux.die.net/man/3/normalize_vector"
---

# normalize_vector(3) - Linux man page

## Name

normalize_vector, normalize_vector_f - Converts the vector to a unit vector. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**void normalize_vector(fixed *x, fixed *y, fixed *z);**

**void normalize_vector_f(float *x, float *y, float *z);**

## Description

Converts the vector (*x, *y, *z) to a unit vector. This points in the same direction as the original vector, but has a length of one.

## See Also

***[vector_length](https://linux.die.net/man/3/vector_length)** (3)* , ***[dot_product](https://linux.die.net/man/3/dot_product)** (3)* , ***[cross_product](https://linux.die.net/man/3/cross_product)** (3)* , ***[exstars](https://linux.die.net/man/3/exstars)** (3)*