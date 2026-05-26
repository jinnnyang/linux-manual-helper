---
title: "ccosf(3): complex cosine function - Linux man page"
source: "https://linux.die.net/man/3/ccosf"
---

# ccosf(3) - Linux man page

## Name

ccos, ccosf, ccosl - complex cosine function

## Synopsis

**#include <[complex.h](https://linux.die.net/include/complex.h)>**

**double complex ccos(double complex** *z* **);**  
**float complex ccosf(float complex** *z* **);**  
**long double complex ccosl(long double complex** *z* **);**

Link with *-lm* .

## Description

The complex cosine function is defined as:

```
ccos (z) = (exp(i * z) + exp(-i * z)) / 2
```

## Versions

These functions first appeared in glibc in version 2.1.

## Conforming to

C99.

## See Also

***[cabs](https://linux.die.net/man/3/cabs)** (3)* , ***[cacos](https://linux.die.net/man/3/cacos)** (3)* , ***[csin](https://linux.die.net/man/3/csin)** (3)* , ***[ctan](https://linux.die.net/man/3/ctan)** (3)* , ***[complex](https://linux.die.net/man/7/complex)** (7)*