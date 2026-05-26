---
title: "casin(3): complex arc sine - Linux man page"
source: "https://linux.die.net/man/3/casin"
---

# casin(3) - Linux man page

## Name

casin, casinf, casinl - complex arc sine

## Synopsis

**#include <[complex.h](https://linux.die.net/include/complex.h)>**

**double complex casin(double complex** *z* **);**  
**float complex casinf(float complex** *z* **);**  
**long double complex casinl(long double complex** *z* **);**

Link with *-lm* .

## Description

The **casin** () function calculates the complex arc sine of *z* . If *y = **casin** (z)* , then *z = **csin** (y)* . The real part of *y* is chosen in the interval [-pi/2,pi/2].

One has:

```
casin (z) = -i clog(iz + csqrt(1 - z * z))
```

## Versions

These functions first appeared in glibc in version 2.1.

## Conforming to

C99.

## See Also

***[clog](https://linux.die.net/man/3/clog)** (3)* , ***[csin](https://linux.die.net/man/3/csin)** (3)* , ***[complex](https://linux.die.net/man/7/complex)** (7)*

## Referenced By

**[asin](https://linux.die.net/man/3/asin)** (3)