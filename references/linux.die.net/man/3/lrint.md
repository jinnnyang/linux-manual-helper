---
title: "lrint(3): round to nearest integer - Linux man page"
source: "https://linux.die.net/man/3/lrint"
---

# lrint(3) - Linux man page

## Name

lrint, lrintf, lrintl, llrint, llrintf, llrintl - round to nearest integer

## Synopsis

```
#include <math.h>

long int lrint(double   x  );
long int lrintf(float   x  );
long int lrintl(long double   x  );

long long int llrint(double   x  );
long long int llrintf(float   x  );
long long int llrintl(long double   x  );
```

Link with *-lm* .

Feature Test Macro Requirements for glibc (see **[feature_test_macros](https://linux.die.net/man/7/feature_test_macros)** (7)):

All functions shown above:
: _XOPEN_SOURCE >= 600 || _ISOC99_SOURCE || _POSIX_C_SOURCE >= 200112L;  
  or *cc -std=c99*

## Description

These functions round their argument to the nearest integer value, using the current rounding direction (see **[fesetround](https://linux.die.net/man/3/fesetround)** (3)).

Note that unlike **[rint](https://linux.die.net/man/3/rint)** (3), etc., the return type of these functions differs from that of their arguments.

## Return Value

These functions return the rounded integer value.

If *x* is a NaN or an infinity, or the rounded value is too large to be stored in a *long* ( *long long* in the case of the **ll*** functions) then a domain error occurs, and the return value is unspecified.

## Errors

See **[math_error](https://linux.die.net/man/7/math_error)** (7) for information on how to determine whether an error has occurred when calling these functions.

The following errors can occur:

Domain error: *x* is a NaN or infinite, or the rounded value is too large
: An invalid floating-point exception ( **FE_INVALID** ) is raised.

These functions do not set *errno* .

## Versions

These functions first appeared in glibc in version 2.1.

## Conforming To

C99, POSIX.1-2001.

## See Also

**[ceil](https://linux.die.net/man/3/ceil)** (3), **[floor](https://linux.die.net/man/3/floor)** (3), **[lround](https://linux.die.net/man/3/lround)** (3), **[nearbyint](https://linux.die.net/man/3/nearbyint)** (3), **[rint](https://linux.die.net/man/3/rint)** (3), **[round](https://linux.die.net/man/3/round)** (3)

## Referenced By

**[trunc](https://linux.die.net/man/3/trunc)** (3)