---
title: "csinh(3): complex hyperbolic sine - Linux man page"
source: "https://linux.die.net/man/3/csinh"
---

# csinh(3) - Linux man page

## Name

csinh, csinhf, csinhl - complex hyperbolic sine

## Synopsis

**#include <[complex.h](https://linux.die.net/include/complex.h)>**

**double complex csinh(double complex** *z* **);**  
**float complex csinhf(float complex** *z* **);**  
**long double complex csinhl(long double complex** *z* **);**

Link with *-lm* .

## Description

The complex hyperbolic sine function is defined as:

```
csinh (z) = ( exp (z)-exp(-z))/2
```

## Versions

These functions first appeared in glibc in version 2.1.

## Conforming to

C99.

## See Also

***[cabs](https://linux.die.net/man/3/cabs)** (3)* , ***[casinh](https://linux.die.net/man/3/casinh)** (3)* , ***[ccosh](https://linux.die.net/man/3/ccosh)** (3)* , ***[ctanh](https://linux.die.net/man/3/ctanh)** (3)* , ***[complex](https://linux.die.net/man/7/complex)** (7)*

## Referenced By

**[sinh](https://linux.die.net/man/3/sinh)** (3)