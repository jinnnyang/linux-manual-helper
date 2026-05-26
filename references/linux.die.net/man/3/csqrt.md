---
title: "csqrt(3): complex square root - Linux man page"
source: "https://linux.die.net/man/3/csqrt"
---

# csqrt(3) - Linux man page

## Name

csqrt, csqrtf, csqrtl - complex square root

## Synopsis

**#include <[complex.h](https://linux.die.net/include/complex.h)>**

**double complex csqrt(double complex** *z* **);**  
**float complex csqrtf(float complex** *z* **);**  
**long double complex csqrtl(long double complex** *z* **);**

Link with *-lm* .

## Description

Calculate the square root of a given complex number, with nonnegative real part, and with a branch cut along the negative real axis. (That means that *csqrt(-1+eps*I)* will be close to I while *csqrt(-1-eps*I)* will be close to -I, *if eps* is a small positive real number.)

## Versions

These functions first appeared in glibc in version 2.1.

## Conforming to

C99.

## See Also

***[cabs](https://linux.die.net/man/3/cabs)** (3)* , ***[cexp](https://linux.die.net/man/3/cexp)** (3)* , ***[complex](https://linux.die.net/man/7/complex)** (7)*

## Referenced By

**[conj](https://linux.die.net/man/3/conj)** (3), **[sqrt](https://linux.die.net/man/3/sqrt)** (3)