---
title: "cpow(3): complex power function - Linux man page"
source: "https://linux.die.net/man/3/cpow"
---

# cpow(3) - Linux man page

## Name

cpow, cpowf, cpowl - complex power function

## Synopsis

```
#include <complex.h>
double complex cpow(double complex x, complex double z);
float complex cpowf(float complex x, complex float z);
long double complex cpowl(long double complex x,
   complex long double z);
Link with -lm.
```

## Description

The function calculates *x* raised to the power *z* . (With a branch cut for *x* along the negative real axis.)

## Versions

These functions first appeared in glibc in version 2.1.

## Conforming to

C99.

## See Also

***[cabs](https://linux.die.net/man/3/cabs)** (3)* , ***[pow](https://linux.die.net/man/3/pow)** (3)* , ***[complex](https://linux.die.net/man/7/complex)** (7)*

## Referenced By

**[cexp](https://linux.die.net/man/3/cexp)** (3)