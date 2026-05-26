---
title: "clog10(3): base-10 logarithm of complex number - Linux man page"
source: "https://linux.die.net/man/3/clog10"
---

# clog10(3) - Linux man page

## Name

clog10, clog10f, clog10l - base-10 logarithm of a complex number

## Synopsis

**#define _GNU_SOURCE** /* See ***[feature_test_macros](https://linux.die.net/man/7/feature_test_macros)** (7)* */  
**#include <[complex.h](https://linux.die.net/include/complex.h)>**

**double complex clog10(double complex** *z* **);**  
**float complex clog10f(float complex** *z* **);**  
**long double complex clog10l(long double complex** *z* **);**

Link with *-lm* .

## Description

The call ***clog10** (z)* is equivalent to ***clog** (z)/ **log** (10)* . The other functions perform the same task for *float* and *long double* .

Note that *z* close to zero will cause an overflow.

## Versions

These functions first appeared in glibc in version 2.1.

## Conforming to

This function is a GNU extension. It is reserved for future use in C99.

## See Also

***[cabs](https://linux.die.net/man/3/cabs)** (3)* , ***[cexp](https://linux.die.net/man/3/cexp)** (3)* , ***[clog](https://linux.die.net/man/3/clog)** (3)* , ***[clog2](https://linux.die.net/man/3/clog2)** (3)* , ***[complex](https://linux.die.net/man/7/complex)** (7)*

## Referenced By

**[cexp2](https://linux.die.net/man/3/cexp2)** (3), **[log10](https://linux.die.net/man/3/log10)** (3)