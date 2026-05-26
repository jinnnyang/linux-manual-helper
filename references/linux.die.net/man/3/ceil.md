---
title: ceil(3) - Linux man page
source: "https://linux.die.net/man/3/ceil"
---

# ceil(3) - Linux man page

## Name

ceil, ceilf, ceill - ceiling function: smallest integral value not less than argument

## Synopsis

```
#include <math.h>

double ceil(double   x  );
float ceilf(float   x  );
long double ceill(long double   x  );
```

Link with *-lm* .

Feature Test Macro Requirements for glibc (see **[feature_test_macros](https://linux.die.net/man/7/feature_test_macros)** (7)):

**ceilf** (), **ceill** ():
: _BSD_SOURCE || _SVID_SOURCE || _XOPEN_SOURCE >= 600 || _ISOC99_SOURCE || _POSIX_C_SOURCE >= 200112L;  
  or *cc -std=c99*

## Description

These functions return the smallest integral value that is not less than *x* .

For example, *ceil(0.5)* is 1.0, and *ceil(-0.5)* is 0.0.

## Return Value

These functions return the ceiling of *x* .

If *x* is integral, +0, -0, NaN, or infinite, *x* itself is returned.

## Errors

No errors occur. POSIX.1-2001 documents a range error for overflows, but see NOTES.

## Conforming To

C99, POSIX.1-2001. The variant returning *double* also conforms to SVr4, 4.3BSD, C89.

## Notes

SUSv2 and POSIX.1-2001 contain text about overflow (which might set *errno* to **ERANGE** , or raise an **FE_OVERFLOW** exception). In practice, the result cannot overflow on any current machine, so this error-handling stuff is just nonsense. (More precisely, overflow can happen only when the maximum value of the exponent is smaller than the number of mantissa bits. For the IEEE-754 standard 32-bit and 64-bit floating-point numbers the maximum value of the exponent is 128 (respectively, 1024), and the number of mantissa bits is 24 (respectively, 53).)

The integral value returned by these functions may be too large to store in an integer type ( *int* , *long* , etc.). To avoid an overflow, which will produce undefined results, an application should perform a range check on the returned value before assigning it to an integer type.

## See Also

**[floor](https://linux.die.net/man/3/floor)** (3), **[lrint](https://linux.die.net/man/3/lrint)** (3), **[nearbyint](https://linux.die.net/man/3/nearbyint)** (3), **[rint](https://linux.die.net/man/3/rint)** (3), **[round](https://linux.die.net/man/3/round)** (3), **[trunc](https://linux.die.net/man/3/trunc)** (3)

## Referenced By

**[fabs](https://linux.die.net/man/3/fabs)** (3), **[im_ceil](https://linux.die.net/man/3/im_ceil)** (3), **[imaxabs](https://linux.die.net/man/3/imaxabs)** (3), **[lround](https://linux.die.net/man/3/lround)** (3)