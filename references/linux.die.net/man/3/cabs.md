---
title: "cabs(3): absolute value of complex number - Linux man page"
source: "https://linux.die.net/man/3/cabs"
---

# cabs(3) - Linux man page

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

## Referenced By

**[cacosh](https://linux.die.net/man/3/cacosh)** (3), **[carg](https://linux.die.net/man/3/carg)** (3), **[casinh](https://linux.die.net/man/3/casinh)** (3), **[catanh](https://linux.die.net/man/3/catanh)** (3), **[ccos](https://linux.die.net/man/3/ccos)** (3), **[ccosh](https://linux.die.net/man/3/ccosh)** (3), **[cexp](https://linux.die.net/man/3/cexp)** (3), **[cexp2](https://linux.die.net/man/3/cexp2)** (3), **[clog](https://linux.die.net/man/3/clog)** (3), **[clog10](https://linux.die.net/man/3/clog10)** (3), **[clog2](https://linux.die.net/man/3/clog2)** (3), **[complex](https://linux.die.net/man/5/complex)** (5), **[conj](https://linux.die.net/man/3/conj)** (3), **[cpow](https://linux.die.net/man/3/cpow)** (3), **[cproj](https://linux.die.net/man/3/cproj)** (3), **[creal](https://linux.die.net/man/3/creal)** (3), **[csin](https://linux.die.net/man/3/csin)** (3), **[csinh](https://linux.die.net/man/3/csinh)** (3), **[csqrt](https://linux.die.net/man/3/csqrt)** (3), **[ctan](https://linux.die.net/man/3/ctan)** (3), **[ctanh](https://linux.die.net/man/3/ctanh)** (3), **[fabs](https://linux.die.net/man/3/fabs)** (3), **[imaxabs](https://linux.die.net/man/3/imaxabs)** (3)