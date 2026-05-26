---
title: "tanhl(3): hyperbolic tangent function - Linux man page"
source: "https://linux.die.net/man/3/tanhl"
---

# tanhl(3) - Linux man page

## Name

tanh, tanhf, tanhl - hyperbolic tangent function

## Synopsis

```
#include <math.h>

double tanh(double   x  );
float tanhf(float   x  );
long double tanhl(long double   x  );
```

Link with *-lm* .

Feature Test Macro Requirements for glibc (see **[feature_test_macros](https://linux.die.net/man/7/feature_test_macros)** (7)):

**tanhf** (), **tanhl** ():
: _BSD_SOURCE || _SVID_SOURCE || _XOPEN_SOURCE >= 600 || _ISOC99_SOURCE || _POSIX_C_SOURCE >= 200112L;  
  or *cc -std=c99*

## Description

The **tanh** () function returns the hyperbolic tangent of *x* , which is defined mathematically as:

```
tanh (x) =  sinh (x) /  cosh (x)
```

## Return Value

On success, these functions return the hyperbolic tangent of *x* .

If *x* is a NaN, a NaN is returned.

If *x* is +0 (-0), +0 (-0) is returned.

If *x* is positive infinity (negative infinity), +1 (-1) is returned.

## Errors

No errors occur.

## Conforming To

C99, POSIX.1-2001. The variant returning *double* also conforms to SVr4, 4.3BSD, C89.

## See Also

**[acosh](https://linux.die.net/man/3/acosh)** (3), **[asinh](https://linux.die.net/man/3/asinh)** (3), **[atanh](https://linux.die.net/man/3/atanh)** (3), **[cosh](https://linux.die.net/man/3/cosh)** (3), **[ctanh](https://linux.die.net/man/3/ctanh)** (3), **[sinh](https://linux.die.net/man/3/sinh)** (3)