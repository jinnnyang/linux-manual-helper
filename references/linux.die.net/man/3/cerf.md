---
title: "cerf(3): complex error function - Linux man page"
source: "https://linux.die.net/man/3/cerf"
---

# cerf(3) - Linux man page

## Name

cerf, cerff, cerfl, cerfc, cerfcf, cerfcl - complex error function

## Synopsis

**#include <[complex.h](https://linux.die.net/include/complex.h)>**

**double complex cerf(double complex** *z* **);**  
**float complex cerff(float complex** *z* **);**  
**long double complex cerfl(long double complex** *z* **);**

**double complex cerfc(double complex** *z* **);**  
**float complex cerfcf(float complex** *z* **);**  
**long double complex cerfcl(long double complex** *z* **);**

Link with *-lm* .

## Description

The (unimplemented) function **cerf** () is the complex version of the error function. **erf** (z) = 2/ *sqrt(pi)* * integral from 0 to z of exp(-t*t) dt. The function **cerfc** () is defined as **cerfc** (z) = **1-cerf** (z).

## Conforming to

The function names are reserved for future use in C99.

## Availability

Not yet in glibc, as at version 2.12.

## See Also

***[erf](https://linux.die.net/man/3/erf)** (3)* , ***[complex](https://linux.die.net/man/7/complex)** (7)*

## Referenced By

**[erfc](https://linux.die.net/man/3/erfc)** (3)