---
title: "ctanh(3): complex hyperbolic tangent - Linux man page"
source: "https://linux.die.net/man/3/ctanh"
---

# ctanh(3) - Linux man page

## Name

ctanh, ctanhf, ctanhl - complex hyperbolic tangent

## Synopsis

**#include <[complex.h](https://linux.die.net/include/complex.h)>**

**double complex ctanh(double complex** *z* **);**  
**float complex ctanhf(float complex** *z* **);**  
**long double complex ctanhl(long double complex** *z* **);**

Link with *-lm* .

## Description

The complex hyperbolic tangent function is defined mathematically as:

```
ctanh (z) =  csinh (z) /  ccosh (z)
```

## Versions

These functions first appeared in glibc in version 2.1.

## Conforming to

C99.

## See Also

***[cabs](https://linux.die.net/man/3/cabs)** (3)* , ***[catanh](https://linux.die.net/man/3/catanh)** (3)* , ***[ccosh](https://linux.die.net/man/3/ccosh)** (3)* , ***[csinh](https://linux.die.net/man/3/csinh)** (3)* , ***[complex](https://linux.die.net/man/7/complex)** (7)*

## Referenced By

**[tanh](https://linux.die.net/man/3/tanh)** (3)