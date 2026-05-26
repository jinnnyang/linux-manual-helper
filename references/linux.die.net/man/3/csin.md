---
title: "csin(3): complex sine function - Linux man page"
source: "https://linux.die.net/man/3/csin"
---

# csin(3) - Linux man page

## Name

csin, csinf, csinl - complex sine function

## Synopsis

**#include <[complex.h](https://linux.die.net/include/complex.h)>**

**double complex csin(double complex** *z* **);**  
**float complex csinf(float complex** *z* **);**  
**long double complex csinl(long double complex** *z* **);**

Link with *-lm* .

## Description

The complex sine function is defined as:

```
csin (z) = (exp(i * z) - exp(-i * z)) / (2 * i)
```

## Versions

These functions first appeared in glibc in version 2.1.

## Conforming to

C99.

## See Also

***[cabs](https://linux.die.net/man/3/cabs)** (3)* , ***[casin](https://linux.die.net/man/3/casin)** (3)* , ***[ccos](https://linux.die.net/man/3/ccos)** (3)* , ***[ctan](https://linux.die.net/man/3/ctan)** (3)* , ***[complex](https://linux.die.net/man/7/complex)** (7)*

## Referenced By

**[sin](https://linux.die.net/man/3/sin)** (3)