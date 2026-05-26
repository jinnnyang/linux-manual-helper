---
title: "cexp2l(3): base-2 exponent of complex number - Linux man page"
source: "https://linux.die.net/man/3/cexp2l"
---

# cexp2l(3) - Linux man page

## Name

cexp2, cexp2f, cexp2l - base-2 exponent of a complex number

## Synopsis

**#include <[complex.h](https://linux.die.net/include/complex.h)>**

**double complex cexp2(double complex** *z* **);**  
**float complex cexp2f(float complex** *z* **);**  
**long double complex cexp2l(long double complex** *z* **);**

Link with *-lm* .

## Description

The function returns 2 raised to the power of *z* .

## Conforming to

These function names are reserved for future use in C99.

## Availability

Not yet in glibc, as at version 2.17.

## See Also

***[cabs](https://linux.die.net/man/3/cabs)** (3)* , ***[cexp](https://linux.die.net/man/3/cexp)** (3)* , ***[clog10](https://linux.die.net/man/3/clog10)** (3)* , ***[complex](https://linux.die.net/man/7/complex)** (7)*