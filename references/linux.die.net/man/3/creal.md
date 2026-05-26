---
title: "creal(3): real part of complex number - Linux man page"
source: "https://linux.die.net/man/3/creal"
---

# creal(3) - Linux man page

## Name

creal, crealf, creall - get real part of a complex number

## Synopsis

**#include <[complex.h](https://linux.die.net/include/complex.h)>**

**double creal(double complex** *z* **);**  
**float crealf(float complex** *z* **);**  
**long double creall(long double complex** *z* **);**

Link with *-lm* .

## Description

The **creal** () function returns the real part of the complex number *z* .

One has:

```
z =  creal (z) + I *  cimag (z)
```

## Versions

These functions first appeared in glibc in version 2.1.

## Conforming to

C99.

## Notes

The gcc supports also __real__. That is a GNU extension.

## See Also

***[cabs](https://linux.die.net/man/3/cabs)** (3)* , ***[cimag](https://linux.die.net/man/3/cimag)** (3)* , ***[complex](https://linux.die.net/man/7/complex)** (7)*

## Referenced By

**[complex](https://linux.die.net/man/5/complex)** (5)