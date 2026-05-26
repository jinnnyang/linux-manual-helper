---
title: "casinhf(3): complex arc sine hyperbolic - Linux man page"
source: "https://linux.die.net/man/3/casinhf"
---

# casinhf(3) - Linux man page

## Name

casinh, casinhf, casinhl - complex arc sine hyperbolic

## Synopsis

**#include <[complex.h](https://linux.die.net/include/complex.h)>**

**double complex casinh(double complex** *z* **);**  
**float complex casinhf(float complex** *z* **);**  
**long double complex casinhl(long double complex** *z* **);**

Link with *-lm* .

## Description

The **casinh** () function calculates the complex arc hyperbolic sine of *z* . If *y = **casinh** (z)* , then *z = **csinh** (y)* . The imaginary part of *y* is chosen in the interval [-pi/2,pi/2].

One has:

```
casinh (z) = clog(z + csqrt(z * z + 1))
```

## Versions

These functions first appeared in glibc in version 2.1.

## Conforming to

C99.

## See Also

***[asinh](https://linux.die.net/man/3/asinh)** (3)* , ***[cabs](https://linux.die.net/man/3/cabs)** (3)* , ***[cimag](https://linux.die.net/man/3/cimag)** (3)* , ***[csinh](https://linux.die.net/man/3/csinh)** (3)* , ***[complex](https://linux.die.net/man/7/complex)** (7)*