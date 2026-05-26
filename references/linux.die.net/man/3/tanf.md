---
title: "tanf(3): tangent function - Linux man page"
source: "https://linux.die.net/man/3/tanf"
---

# tanf(3) - Linux man page

## Name

tan, tanf, tanl - tangent function

## Synopsis

```
#include <math.h>

double tan(double   x  );
float tanf(float   x  );
long double tanl(long double   x  );
```

Link with *-lm* .

Feature Test Macro Requirements for glibc (see **[feature_test_macros](https://linux.die.net/man/7/feature_test_macros)** (7)):

**tanf** (), **tanl** ():
: _BSD_SOURCE || _SVID_SOURCE || _XOPEN_SOURCE >= 600 || _ISOC99_SOURCE || _POSIX_C_SOURCE >= 200112L;  
  or *cc -std=c99*

## Description

The **tan** () function returns the tangent of *x* , where *x* is given in radians.

## Return Value

On success, these functions return the tangent of *x* .

If *x* is a NaN, a NaN is returned.

If *x* is positive infinity or negative infinity, a domain error occurs, and a NaN is returned.

If the correct result would overflow, a range error occurs, and the functions return **HUGE_VAL** , **HUGE_VALF** , or **HUGE_VALL** , respectively, with the mathematically correct sign.

## Errors

See **[math_error](https://linux.die.net/man/7/math_error)** (7) for information on how to determine whether an error has occurred when calling these functions.

The following errors can occur:

Domain error: *x* is an infinity
: *errno* is set to **EDOM** (but see BUGS). An invalid floating-point exception ( **FE_INVALID** ) is raised.

Range error: result overflow
: An overflow floating-point exception ( **FE_OVERFLOW** ) is raised.

## Conforming To

C99, POSIX.1-2001. The variant returning *double* also conforms to SVr4, 4.3BSD, C89.

## Bugs

Before version 2.10, the glibc implementation did not set *errno* to **EDOM** when a domain error occurred.

## See Also

**[acos](https://linux.die.net/man/3/acos)** (3), **[asin](https://linux.die.net/man/3/asin)** (3), **[atan](https://linux.die.net/man/3/atan)** (3), **[atan2](https://linux.die.net/man/3/atan2)** (3), **[cos](https://linux.die.net/man/3/cos)** (3), **[ctan](https://linux.die.net/man/3/ctan)** (3), **[sin](https://linux.die.net/man/3/sin)** (3)