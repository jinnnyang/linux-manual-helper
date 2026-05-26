---
title: ilogbf(3) - Linux man page
source: "https://linux.die.net/man/3/ilogbf"
---

# ilogbf(3) - Linux man page

## Name

ilogb, ilogbf, ilogbl - get integer exponent of a floating-point value

## Synopsis

**#include <[math.h](https://linux.die.net/include/math.h)>**

**int ilogb(double** *x* **);  
int ilogbf(float** *x* **);  
int ilogbl(long double** *x* **);**

Link with *-lm* .

Feature Test Macro Requirements for glibc (see **[feature_test_macros](https://linux.die.net/man/7/feature_test_macros)** (7)):

**ilogb** ():
: _BSD_SOURCE || _SVID_SOURCE || _XOPEN_SOURCE >= 500 || _XOPEN_SOURCE && _XOPEN_SOURCE_EXTENDED || _ISOC99_SOURCE || _POSIX_C_SOURCE >= 200112L;  
  or *cc -std=c99*

**ilogbf** (), **ilogbl** ():
: _BSD_SOURCE || _SVID_SOURCE || _XOPEN_SOURCE >= 600 || _ISOC99_SOURCE || _POSIX_C_SOURCE >= 200112L;  
  or *cc -std=c99*

## Description

These functions return the exponent part of their argument as a signed integer. When no error occurs, these functions are equivalent to the corresponding **[logb](https://linux.die.net/man/3/logb)** (3) functions, cast to *int* .

## Return Value

On success, these functions return the exponent of *x* , as a signed integer.

If *x* is zero, then a domain error occurs, and the functions return **FP_ILOGB0** .

If *x* is a NaN, then a domain error occurs, and the functions return **FP_ILOGBNAN** .

If *x* is negative infinity or positive infinity, then a domain error occurs, and the functions return **INT_MAX** .

## Errors

See **[math_error](https://linux.die.net/man/7/math_error)** (7) for information on how to determine whether an error has occurred when calling these functions.

The following errors can occur:

Domain error: *x* is 0 or a NaN
: An invalid floating-point exception ( **FE_INVALID** ) is raised.
: These functions do not set *errno* for this case.

Domain error: *x* is an infinity
: These functions do not set *errno* or raise an exception for this case.

## Conforming To

C99, POSIX.1-2001.

## See Also

**[log](https://linux.die.net/man/3/log)** (3), **[logb](https://linux.die.net/man/3/logb)** (3), **[significand](https://linux.die.net/man/3/significand)** (3)