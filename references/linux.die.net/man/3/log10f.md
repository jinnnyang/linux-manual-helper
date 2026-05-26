---
title: "log10f(3): base-10 logarithmic function - Linux man page"
source: "https://linux.die.net/man/3/log10f"
---

# log10f(3) - Linux man page

## Name

log10, log10f, log10l - base-10 logarithmic function

## Synopsis

```
#include <math.h>

double log10(double   x  );
float log10f(float   x  );
long double log10l(long double   x  );
```

Link with *-lm* .

Feature Test Macro Requirements for glibc (see **[feature_test_macros](https://linux.die.net/man/7/feature_test_macros)** (7)):

**log10f** (), **log10l** ():
: _BSD_SOURCE || _SVID_SOURCE || _XOPEN_SOURCE >= 600 || _ISOC99_SOURCE || _POSIX_C_SOURCE >= 200112L;  
  or *cc -std=c99*

## Description

The **log10** () function returns the base 10 logarithm of *x* .

## Return Value

On success, these functions return the base 10 logarithm of *x* .

For special cases, including where *x* is 0, 1, negative, infinity, or NaN, see **[log](https://linux.die.net/man/3/log)** (3).

## Errors

See **[math_error](https://linux.die.net/man/7/math_error)** (7) for information on how to determine whether an error has occurred when calling these functions.

For a discussion of the errors that can occur for these functions, see **[log](https://linux.die.net/man/3/log)** (3).

## Conforming To

C99, POSIX.1-2001. The variant returning *double* also conforms to SVr4, 4.3BSD, C89.

## See Also

**[cbrt](https://linux.die.net/man/3/cbrt)** (3), **[clog10](https://linux.die.net/man/3/clog10)** (3), **[exp10](https://linux.die.net/man/3/exp10)** (3), **[log](https://linux.die.net/man/3/log)** (3), **[log2](https://linux.die.net/man/3/log2)** (3), **[sqrt](https://linux.die.net/man/3/sqrt)** (3)