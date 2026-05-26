---
title: itofix(3) - Linux man page
source: "https://linux.die.net/man/3/itofix"
---

# itofix(3) - Linux man page

## Name

itofix - Converts an integer to fixed point. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**fixed itofix(int x);**

## Description

Converts an integer to fixed point. This is the same thing as x<<16. Remember that overflows (trying to convert an integer greater than 32767) and underflows (trying to convert an integer lesser than -32768) are not detected even in debug builds! The values simply "wrap around". Example:

```
fixed number;
/* This conversion is OK. */
number =  itofix (100);
ASSERT(fixtoi(number) == 100);
number =  itofix (64000);
/* This check will fail in debug builds. */
ASSERT(fixtoi(number) == 64000);
```

## Return Value

Returns the value of the integer converted to fixed point ignoring overflows.

## See Also

***[fixtoi](https://linux.die.net/man/3/fixtoi)** (3)* , ***[ftofix](https://linux.die.net/man/3/ftofix)** (3)* , ***[fixtof](https://linux.die.net/man/3/fixtof)** (3)* , ***[ex12bit](https://linux.die.net/man/3/ex12bit)** (3)* , ***[ex3buf](https://linux.die.net/man/3/ex3buf)** (3)* , ***[ex3d](https://linux.die.net/man/3/ex3d)** (3)* , ***[exblend](https://linux.die.net/man/3/exblend)** (3)* , ***[excustom](https://linux.die.net/man/3/excustom)** (3)* , ***[exfixed](https://linux.die.net/man/3/exfixed)** (3)* , ***[exlights](https://linux.die.net/man/3/exlights)** (3)* , ***[exspline](https://linux.die.net/man/3/exspline)** (3)* , ***[exsprite](https://linux.die.net/man/3/exsprite)** (3)* , ***[exstars](https://linux.die.net/man/3/exstars)** (3)*

## Referenced By

**[rotate_sprite](https://linux.die.net/man/3/rotate_sprite)** (3)