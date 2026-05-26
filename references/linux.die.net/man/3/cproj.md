---
title: "cproj(3): project into Riemann Sphere - Linux man page"
source: "https://linux.die.net/man/3/cproj"
---

# cproj(3) - Linux man page

## Name

cproj, cprojf, cprojl - project into Riemann Sphere

## Synopsis

**#include <[complex.h](https://linux.die.net/include/complex.h)>**

**double complex cproj(double complex** *z* **);**  
**float complex cprojf(float complex** *z* **);**  
**long double complex cprojl(long double complex** *z* **);**

Link with *-lm* .

## Description

This function projects a point in the plane onto the surface of a Riemann Sphere, the one-point compactification of the complex plane. Each finite point *z* projects to *z* itself. Every complex infinite value is projected to a single infinite value, namely to positive infinity on the real axis.

## Versions

These functions first appeared in glibc in version 2.1.

## Conforming to

C99.

## Notes

In glibc 2.11 and earlier, the implementation does something different (a *stereographic* projection onto a Riemann Sphere).

## See Also

***[cabs](https://linux.die.net/man/3/cabs)** (3)* , ***[complex](https://linux.die.net/man/7/complex)** (7)*