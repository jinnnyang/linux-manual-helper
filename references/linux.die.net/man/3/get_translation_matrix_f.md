---
title: get_translation_matrix_f(3) - Linux man page
source: "https://linux.die.net/man/3/get_translation_matrix_f"
---

# get_translation_matrix_f(3) - Linux man page

## Name

get_translation_matrix, get_translation_matrix_f - Constructs a translation matrix. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**void get_translation_matrix(MATRIX *m, fixed x, fixed y, fixed z);**

**void get_translation_matrix_f(MATRIX_f *m, float x, float y, float z);**

## Description

Constructs a translation matrix, storing it in m. When applied to the point (px, py, pz), this matrix will produce the point (px+x, py+y, pz+z). In other words, it moves things sideways.

## See Also

***[apply_matrix](https://linux.die.net/man/3/apply_matrix)** (3)* , ***[get_transformation_matrix](https://linux.die.net/man/3/get_transformation_matrix)** (3)* , ***[qtranslate_matrix](https://linux.die.net/man/3/qtranslate_matrix)** (3)* , ***[exstars](https://linux.die.net/man/3/exstars)** (3)*

## Referenced By

**[exscn3d](https://linux.die.net/man/3/exscn3d)** (3)