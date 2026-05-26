---
title: "cabsf(3): absolute value of complex number - Linux man page"
source: "https://linux.die.net/man/3/cabsf"
---

# cabsf(3) - Linux man page

## Name

cabs, cabsf, cabsl - absolute value of a complex number

## Synopsis

**#include <[complex.h](https://linux.die.net/include/complex.h)>**

**double cabs(double complex** *z* **);**  
**float cabsf(float complex** *z* **);**  
**long double cabsl(long double complex** *z* **);**

Link with *-lm* .

## Description

The **cabs** () function returns the absolute value of the complex number *z* . The result is a real number.

## Versions

These functions first appeared in glibc in version 2.1.

## Conforming to

C99.

## Notes

The function is actually an alias for *hypot(a, b)* (or, equivalently, *sqrt(a*a + b*b)* ).

## See Also

***[abs](https://linux.die.net/man/3/abs)** (3)* , ***[cimag](https://linux.die.net/man/3/cimag)** (3)* , ***[hypot](https://linux.die.net/man/3/hypot)** (3)* , ***[complex](https://linux.die.net/man/7/complex)** (7)*