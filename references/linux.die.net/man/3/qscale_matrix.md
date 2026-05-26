---
title: qscale_matrix(3) - Linux man page
source: "https://linux.die.net/man/3/qscale_matrix"
---

# qscale_matrix(3) - Linux man page

## Name

qscale_matrix, qscale_matrix_f - Optimised routine for scaling an already generated matrix. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**void qscale_matrix(MATRIX *m, fixed scale);**

**void qscale_matrix_f(MATRIX_f *m, float scale);**

## Description

Optimised routine for scaling an already generated matrix: this simply adds in the scale factor, so there is no need to build two temporary matrices and then multiply them together.

## See Also

***[get_scaling_matrix](https://linux.die.net/man/3/get_scaling_matrix)** (3)*