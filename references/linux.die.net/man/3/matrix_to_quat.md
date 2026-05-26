---
title: matrix_to_quat(3) - Linux man page
source: "https://linux.die.net/man/3/matrix_to_quat"
---

# matrix_to_quat(3) - Linux man page

## Name

matrix_to_quat - Constructs a quaternion from a rotation matrix. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**void matrix_to_quat(const MATRIX_f *m, QUAT *q);**

## Description

Constructs a quaternion from a rotation matrix. Translation is discarded during the conversion. Use get_align_matrix_f() if the matrix is not orthonormalized, because strange things may happen otherwise.