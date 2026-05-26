---
title: get_scaling_matrix_f(3) - Linux man page
source: "https://linux.die.net/man/3/get_scaling_matrix_f"
---

# get_scaling_matrix_f(3) - Linux man page

## Name

get_scaling_matrix, get_scaling_matrix_f - Constructs a scaling matrix. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**void get_scaling_matrix(MATRIX *m, fixed x, fixed y, fixed z);**

**void get_scaling_matrix_f(MATRIX_f *m, float x, float y, float z);**

## Description

Constructs a scaling matrix, storing it in m. When applied to the point (px, py, pz), this matrix will produce the point (px*x, py*y, pz*z). In other words, it stretches or shrinks things.

## See Also

***[apply_matrix](https://linux.die.net/man/3/apply_matrix)** (3)* , ***[get_transformation_matrix](https://linux.die.net/man/3/get_transformation_matrix)** (3)* , ***[qscale_matrix](https://linux.die.net/man/3/qscale_matrix)** (3)*