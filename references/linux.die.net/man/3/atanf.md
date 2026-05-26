---
title: "atanf(3): arc tangent function - Linux man page"
source: "https://linux.die.net/man/3/atanf"
---

# atanf(3) - Linux man page

## Name

atan, atanf, atanl - arc tangent function

## Synopsis

```
#include <math.h>

double atan(double   x  );
float atanf(float   x  );
long double atanl( long double   x  );
```

Link with *-lm* .

Feature Test Macro Requirements for glibc (see **[feature_test_macros](https://linux.die.net/man/7/feature_test_macros)** (7)):

**atanf** (), **atanl** ():
: _BSD_SOURCE || _SVID_SOURCE || _XOPEN_SOURCE >= 600 || _ISOC99_SOURCE || _POSIX_C_SOURCE >= 200112L;  
  or *cc -std=c99*

## Description

The **atan** () function calculates the principal value of the arc tangent of *x* ; that is the value whose tangent is *x* .

## Return Value

On success, these functions return the principal value of the arc tangent of *x* in radians; the return value is in the range [-pi/2, pi/2].

If *x* is a NaN, a NaN is returned.

If *x* is +0 (-0), +0 (-0) is returned.

If *x* is positive infinity (negative infinity), +pi/2 (-pi/2) is returned.

## Errors

No errors occur.

## Conforming To

C99, POSIX.1-2001. The variant returning *double* also conforms to SVr4, 4.3BSD, C89.

## See Also

**[acos](https://linux.die.net/man/3/acos)** (3), **[asin](https://linux.die.net/man/3/asin)** (3), **[atan2](https://linux.die.net/man/3/atan2)** (3), **[carg](https://linux.die.net/man/3/carg)** (3), **[catan](https://linux.die.net/man/3/catan)** (3), **[cos](https://linux.die.net/man/3/cos)** (3), **[sin](https://linux.die.net/man/3/sin)** (3), **[tan](https://linux.die.net/man/3/tan)** (3)