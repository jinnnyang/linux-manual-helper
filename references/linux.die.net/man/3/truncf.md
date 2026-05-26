---
title: "truncf(3): round to integer, toward zero - Linux man page"
source: "https://linux.die.net/man/3/truncf"
---

# truncf(3) - Linux man page

## Name

trunc, truncf, truncl - round to integer, toward zero

## Synopsis

```
#include <math.h>

double trunc(double   x  );
float truncf(float   x  );
long double truncl(long double   x  );
```

Link with *-lm* .

Feature Test Macro Requirements for glibc (see **[feature_test_macros](https://linux.die.net/man/7/feature_test_macros)** (7)):

**trunc** (), **truncf** (), **truncl** ():
: _XOPEN_SOURCE >= 600 || _ISOC99_SOURCE || _POSIX_C_SOURCE >= 200112L;  
  or *cc -std=c99*

## Description

These functions round *x* to the nearest integer not larger in absolute value.

## Return Value

These functions return the rounded integer value.

If *x* is integral, infinite, or NaN, *x* itself is returned.

## Errors

No errors occur.

## Versions

These functions first appeared in glibc in version 2.1.

## Conforming To

C99, POSIX.1-2001.

## Notes

The integral value returned by these functions may be too large to store in an integer type ( *int* , *long* , etc.). To avoid an overflow, which will produce undefined results, an application should perform a range check on the returned value before assigning it to an integer type.

## See Also

**[ceil](https://linux.die.net/man/3/ceil)** (3), **[floor](https://linux.die.net/man/3/floor)** (3), **[lrint](https://linux.die.net/man/3/lrint)** (3), **[nearbyint](https://linux.die.net/man/3/nearbyint)** (3), **[rint](https://linux.die.net/man/3/rint)** (3), **[round](https://linux.die.net/man/3/round)** (3)