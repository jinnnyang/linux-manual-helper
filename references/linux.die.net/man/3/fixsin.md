---
title: fixsin(3) - Linux man page
source: "https://linux.die.net/man/3/fixsin"
---

# fixsin(3) - Linux man page

## Name

fixsin - Fixed point sine of binary angles. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**fixed fixsin(fixed x);**

## Description

This function finds the sine of a value using a lookup table. The input value must be a fixed point binary angle. Example:

```
fixed angle;
int result;

/* Set the binary angle to 90 degrees. */
angle =  itofix (64);
/* The sine of 90 degrees is one. */
result = fixtoi(fixsin(angle));
ASSERT(result == 1);
```

## Return Value

Returns the sine of a fixed point binary format angle. The return value will be in radians.

## See Also

, ***[ex12bit](https://linux.die.net/man/3/ex12bit)** (3)* , ***[ex3buf](https://linux.die.net/man/3/ex3buf)** (3)* , ***[exblend](https://linux.die.net/man/3/exblend)** (3)* , ***[excustom](https://linux.die.net/man/3/excustom)** (3)* , ***[exspline](https://linux.die.net/man/3/exspline)** (3)* , ***[exupdate](https://linux.die.net/man/3/exupdate)** (3)*