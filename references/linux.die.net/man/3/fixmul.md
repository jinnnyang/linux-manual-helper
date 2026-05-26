---
title: fixmul(3) - Linux man page
source: "https://linux.die.net/man/3/fixmul"
---

# fixmul(3) - Linux man page

## Name

fixmul - Multiplies two fixed point values together. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**fixed fixmul(fixed x, fixed y);**

## Description

A fixed point value can be multiplied or divided by an integer with the normal '*' and '/' operators. To multiply two fixed point values, though, you must use this function.

If an overflow occurs, 'errno' will be set and the maximum possible value will be returned, but 'errno' is not cleared if the operation is successful. This means that if you are going to test for overflow you should set 'errno=0' before calling fixmul(). Example:

```
fixed result;

/* This will put 30000 into 'result'. */
result = fixmul( itofix (10),  itofix (3000));
/* But this overflows, and sets 'errno'. */
result = fixmul( itofix (100),  itofix (3000));
ASSERT(!errno);
```

## Return Value

Returns the clamped result of multiplying 'x' by 'y', setting 'errno' to ERANGE if there was an overflow.

## See Also

***[fixadd](https://linux.die.net/man/3/fixadd)** (3)* , ***[fixsub](https://linux.die.net/man/3/fixsub)** (3)* , ***[fixdiv](https://linux.die.net/man/3/fixdiv)** (3)* , ***[ex3buf](https://linux.die.net/man/3/ex3buf)** (3)* , ***[excustom](https://linux.die.net/man/3/excustom)** (3)* , ***[exfixed](https://linux.die.net/man/3/exfixed)** (3)* , ***[exspline](https://linux.die.net/man/3/exspline)** (3)* , ***[exstars](https://linux.die.net/man/3/exstars)** (3)* , ***[exupdate](https://linux.die.net/man/3/exupdate)** (3)*

## Referenced By

**[fixtorad_r](https://linux.die.net/man/3/fixtorad_r)** (3), **[radtofix_r](https://linux.die.net/man/3/radtofix_r)** (3)