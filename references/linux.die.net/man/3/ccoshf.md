---
title: "ccoshf(3): complex hyperbolic cosine - Linux man page"
source: "https://linux.die.net/man/3/ccoshf"
---

# ccoshf(3) - Linux man page

## Name

ccosh, ccoshf, ccoshl - complex hyperbolic cosine

## Synopsis

**#include <[complex.h](https://linux.die.net/include/complex.h)>**

**double complex ccosh(double complex** *z* **);**  
**float complex ccoshf(float complex** *z* **);**  
**long double complex ccoshl(long double complex** *z* **);**

Link with *-lm* .

## Description

The complex hyperbolic cosine function is defined as:

```
ccosh (z) = ( exp (z)+exp(-z))/2
```

## Versions

These functions first appeared in glibc in version 2.1.

## Conforming to

C99.

## See Also

***[cabs](https://linux.die.net/man/3/cabs)** (3)* , ***[cacosh](https://linux.die.net/man/3/cacosh)** (3)* , ***[csinh](https://linux.die.net/man/3/csinh)** (3)* , ***[ctanh](https://linux.die.net/man/3/ctanh)** (3)* , ***[complex](https://linux.die.net/man/7/complex)** (7)*