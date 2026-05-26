---
title: "huge_vall(3): floating-point constants - Linux man page"
source: "https://linux.die.net/man/3/huge_vall"
---

# huge_vall(3) - Linux man page

## Name

INFINITY, NAN, HUGE_VAL, HUGE_VALF, HUGE_VALL - floating-point constants

## Synopsis

```
#define _ISOC99_SOURCE      /* See  feature_test_macros (7) */
#include <math.h>
INFINITY
NAN
HUGE_VAL
HUGE_VALF
HUGE_VALL
```

## Description

The macro **INFINITY** expands to a *float* constant representing positive infinity.

The macro **NAN** expands to a *float* constant representing a quiet NaN (when supported). A *quiet* NaN is a NaN ("not-a-number") that does not raise exceptions when it is used in arithmetic. The opposite is a *signaling* NaN. See IEC 60559:1989.

The macros **HUGE_VAL** , **HUGE_VALF** , **HUGE_VALL** expand to constants of types *double* , *float* and *long double* , respectively, that represent a large positive value, possibly plus infinity.

## Conforming to

C99.

## Availability

On a glibc system, the macro **HUGE_VAL** is always available. Availability of the **NAN** macro can be tested using **#ifdef NAN** , and similarly for **INFINITY** , **HUGE_VALF** , **HUGE_VALL** . They will be defined by *<[math.h](https://linux.die.net/include/math.h)>* if **_ISOC99_SOURCE** or **_GNU_SOURCE** is defined, or **__STDC_VERSION__** is defined and has a value not less than 199901L.

## See Also

***[fpclassify](https://linux.die.net/man/3/fpclassify)** (3)* , ***[math_error](https://linux.die.net/man/7/math_error)** (7)*