---
title: "cimagl(3): imaginary part of complex number - Linux man page"
source: "https://linux.die.net/man/3/cimagl"
---

# cimagl(3) - Linux man page

## Name

cimag, cimagf, cimagl - get imaginary part of a complex number

## Synopsis

**#include <[complex.h](https://linux.die.net/include/complex.h)>**

**double cimag(double complex** *z* **);**  
**float cimagf(float complex** *z* **);**  
**long double cimagl(long double complex** *z* **);**

Link with *-lm* .

## Description

The **cimag** () function returns the imaginary part of the complex number *z* .

One has:

```
z =  creal (z) + I *  cimag (z)
```

## Versions

These functions first appeared in glibc in version 2.1.

## Conforming to

C99.

## Notes

gcc also supports __imag__. That is a GNU extension.

## See Also

***[cabs](https://linux.die.net/man/3/cabs)** (3)* , ***[creal](https://linux.die.net/man/3/creal)** (3)* , ***[complex](https://linux.die.net/man/7/complex)** (7)*