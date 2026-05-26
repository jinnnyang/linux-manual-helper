---
title: "cexpf(3): complex exponential function - Linux man page"
source: "https://linux.die.net/man/3/cexpf"
---

# cexpf(3) - Linux man page

## Name

cexp, cexpf, cexpl - complex exponential function

## Synopsis

**#include <[complex.h](https://linux.die.net/include/complex.h)>**

**double complex cexp(double complex** *z* **);**  
**float complex cexpf(float complex** *z* **);**  
**long double complex cexpl(long double complex** *z* **);**

Link with *-lm* .

## Description

The function calculates e (2.71828..., the base of natural logarithms) raised to the power of *z* .

One has:

```
cexp(I * z) =  ccos (z) + I *  csin (z)
```

## Versions

These functions first appeared in glibc in version 2.1.

## Conforming to

C99.

## See Also

***[cabs](https://linux.die.net/man/3/cabs)** (3)* , ***[cexp2](https://linux.die.net/man/3/cexp2)** (3)* , ***[clog](https://linux.die.net/man/3/clog)** (3)* , ***[cpow](https://linux.die.net/man/3/cpow)** (3)* , ***[complex](https://linux.die.net/man/7/complex)** (7)*