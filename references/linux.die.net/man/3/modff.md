---
title: modff(3) - Linux man page
source: "https://linux.die.net/man/3/modff"
---

# modff(3) - Linux man page

## Name

modf, modff, modfl - extract signed integral and fractional values from floating-point number

## Synopsis

```
#include <math.h>

double modf(double   x  , double *  iptr  );
float modff(float   x  , float *  iptr  );
long double modfl(long double   x  , long double *  iptr  );
```

Link with *-lm* .

Feature Test Macro Requirements for glibc (see **[feature_test_macros](https://linux.die.net/man/7/feature_test_macros)** (7)):

**modf** (), **modfl** ():
: _BSD_SOURCE || _SVID_SOURCE || _XOPEN_SOURCE >= 600 || _ISOC99_SOURCE || _POSIX_C_SOURCE >= 200112L;  
  or *cc -std=c99*

## Description

The **modf** () function breaks the argument *x* into an integral part and a fractional part, each of which has the same sign as *x* . The integral part is stored in the location pointed to by *iptr* .

## Return Value

The **modf** () function returns the fractional part of *x* .

If *x* is a NaN, a NaN is returned, and **iptr* is set to a NaN.

If *x* is positive infinity (negative infinity), +0 (-0) is returned, and **iptr* is set to positive infinity (negative infinity).

## Errors

No errors occur.

## Conforming To

C99, POSIX.1-2001. The variant returning *double* also conforms to SVr4, 4.3BSD, C89.

## See Also

**[frexp](https://linux.die.net/man/3/frexp)** (3), **[ldexp](https://linux.die.net/man/3/ldexp)** (3)