---
title: "rint(3): round to nearest integer - Linux man page"
source: "https://linux.die.net/man/3/rint"
---

# rint(3) - Linux man page

## Name

nearbyint, nearbyintf, nearbyintl, rint, rintf, rintl - round to nearest integer

## Synopsis

```
#include <math.h>

double nearbyint(double   x  );
float nearbyintf(float   x  );
long double nearbyintl(long double   x  );

double rint(double   x  );
float rintf(float   x  );
long double rintl(long double   x  );
```

Link with *-lm* .

Feature Test Macro Requirements for glibc (see **[feature_test_macros](https://linux.die.net/man/7/feature_test_macros)** (7)):

**nearbyint** (), **nearbyintf** (), **nearbyintl** ():
: _XOPEN_SOURCE >= 600 || _POSIX_C_SOURCE >= 200112L || _ISOC99_SOURCE;  
  or *cc -std=c99*

**rint** ():
: _BSD_SOURCE || _SVID_SOURCE || _XOPEN_SOURCE >= 500 || _XOPEN_SOURCE && _XOPEN_SOURCE_EXTENDED || _ISOC99_SOURCE || _POSIX_C_SOURCE >= 200112L;  
  or *cc -std=c99*

**rintf** (), **rintl** ():
: _BSD_SOURCE || _SVID_SOURCE || _XOPEN_SOURCE >= 600 || _ISOC99_SOURCE || _POSIX_C_SOURCE >= 200112L;  
  or *cc -std=c99*

## Description

The **nearbyint** () functions round their argument to an integer value in floating-point format, using the current rounding direction (see **[fesetround](https://linux.die.net/man/3/fesetround)** (3)) and without raising the *inexact* exception.

The **rint** () functions do the same, but will raise the *inexact* exception ( **FE_INEXACT** , checkable via **[fetestexcept](https://linux.die.net/man/3/fetestexcept)** (3)) when the result differs in value from the argument.

## Return Value

These functions return the rounded integer value.

If *x* is integral, +0, -0, NaN, or infinite, *x* itself is returned.

## Errors

No errors occur. POSIX.1-2001 documents a range error for overflows, but see NOTES.

## Conforming To

C99, POSIX.1-2001.

## Notes

SUSv2 and POSIX.1-2001 contain text about overflow (which might set *errno* to **ERANGE** , or raise an **FE_OVERFLOW** exception). In practice, the result cannot overflow on any current machine, so this error-handling stuff is just nonsense. (More precisely, overflow can happen only when the maximum value of the exponent is smaller than the number of mantissa bits. For the IEEE-754 standard 32-bit and 64-bit floating-point numbers the maximum value of the exponent is 128 (respectively, 1024), and the number of mantissa bits is 24 (respectively, 53).)

If you want to store the rounded value in an integer type, you probably want to use one of the functions described in **[lrint](https://linux.die.net/man/3/lrint)** (3) instead.

## See Also

**[ceil](https://linux.die.net/man/3/ceil)** (3), **[floor](https://linux.die.net/man/3/floor)** (3), **[lrint](https://linux.die.net/man/3/lrint)** (3), **[round](https://linux.die.net/man/3/round)** (3), **[trunc](https://linux.die.net/man/3/trunc)** (3)

## Referenced By

**[fabs](https://linux.die.net/man/3/fabs)** (3), **[im_rint](https://linux.die.net/man/3/im_rint)** (3), **[imaxabs](https://linux.die.net/man/3/imaxabs)** (3), **[lround](https://linux.die.net/man/3/lround)** (3)