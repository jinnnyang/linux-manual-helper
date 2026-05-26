---
title: "carg(3): calculate complex argument - Linux man page"
source: "https://linux.die.net/man/3/carg"
---

# carg(3) - Linux man page

## Name

carg, cargf, cargl - calculate the complex argument

## Synopsis

**#include <[complex.h](https://linux.die.net/include/complex.h)>**

**double carg(double complex** *z* **);**  
**float cargf(float complex** *z* **);**  
**long double cargl(long double complex** *z* **);**

Link with *-lm* .

## Description

A complex number can be described by two real coordinates. One may use rectangular

coordinates and gets

```
z = x + I * y
```

where *x = **creal** (z)* and *y = **cimag** (z)* .

Or one may use polar coordinates and gets

```
z = r * cexp(I * a)
```

where *r = **cabs** (z)* is the "radius", the "modulus", the absolute value of *z* , and *a = **carg** (z)* is the "phase angle", the argument of *z* .

One has:

```
tan( carg (z)) =  cimag (z) /  creal (z)
```

## Return Value

The return value is the range of [-pi,pi].

## Versions

These functions first appeared in glibc in version 2.1.

## Conforming to

C99.

## See Also

***[cabs](https://linux.die.net/man/3/cabs)** (3)* , ***[complex](https://linux.die.net/man/7/complex)** (7)*

## Referenced By

**[atan](https://linux.die.net/man/3/atan)** (3), **[atan2](https://linux.die.net/man/3/atan2)** (3), **[complex](https://linux.die.net/man/5/complex)** (5)