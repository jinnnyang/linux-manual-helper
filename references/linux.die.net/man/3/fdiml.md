---
title: "fdiml(3): positive diff - Linux man page"
source: "https://linux.die.net/man/3/fdiml"
---

# fdiml(3) - Linux man page

## Name

fdim, fdimf, fdiml - positive difference

## Synopsis

**#include <[math.h](https://linux.die.net/include/math.h)>**

**double fdim(double** *x* **, double** *y* **);  
float fdimf(float** *x* **, float** *y* **);  
long double fdiml(long double** *x* **, long double** *y* **);**

Link with *-lm* .

Feature Test Macro Requirements for glibc (see **[feature_test_macros](https://linux.die.net/man/7/feature_test_macros)** (7)):

**fdimf** (), **fdiml** ():
: _XOPEN_SOURCE >= 600 || _ISOC99_SOURCE || _POSIX_C_SOURCE >= 200112L;  
  or *cc -std=c99*

## Description

These functions return the positive difference, max( *x* - *y* ,0), between their arguments.

## Return Value

On success, these functions return the positive difference.

If *x* or *y* is a NaN, a NaN is returned.

If the result overflows, a range error occurs, and the functions return **HUGE_VAL** , **HUGE_VALF** , or **HUGE_VALL** , respectively.

## Errors

See **[math_error](https://linux.die.net/man/7/math_error)** (7) for information on how to determine whether an error has occurred when calling these functions.

The following errors can occur:

Range error: result overflow
: An overflow floating-point exception ( **FE_OVERFLOW** ) is raised.

These functions do not set *errno* .

## Versions

These functions first appeared in glibc in version 2.1.

## Conforming To

C99, POSIX.1-2001.

## See Also

**[fmax](https://linux.die.net/man/3/fmax)** (3)