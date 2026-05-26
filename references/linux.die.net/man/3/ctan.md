---
title: "ctan(3): complex tangent function - Linux man page"
source: "https://linux.die.net/man/3/ctan"
---

# ctan(3) - Linux man page

## Name

ctan, ctanf, ctanl - complex tangent function

## Synopsis

**#include <[complex.h](https://linux.die.net/include/complex.h)>**

**double complex ctan(double complex** *z* **);**  
**float complex ctanf(float complex** *z* **);**  
**long double complex ctanl(long double complex** *z* **);**

Link with *-lm* .

## Description

The complex tangent function is defined as:

```
ctan (z) =  csin (z) /  ccos (z)
```

## Versions

These functions first appeared in glibc in version 2.1.

## Conforming to

C99.

## See Also

***[cabs](https://linux.die.net/man/3/cabs)** (3)* , ***[catan](https://linux.die.net/man/3/catan)** (3)* , ***[ccos](https://linux.die.net/man/3/ccos)** (3)* , ***[csin](https://linux.die.net/man/3/csin)** (3)* , ***[complex](https://linux.die.net/man/7/complex)** (7)*

## Referenced By

**[tan](https://linux.die.net/man/3/tan)** (3)