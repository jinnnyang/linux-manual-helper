---
title: fixtof(3) - Linux man page
source: "https://linux.die.net/man/3/fixtof"
---

# fixtof(3) - Linux man page

## Name

fixtof - Converts a fixed point to floating point. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**double fixtof(fixed x);**

## Description

Converts fixed point to floating point. Example:

```
float result;

/* This will put 33.33333 into 'result'. */
result = fixtof( itofix (100) / 3);
/* This will put 16.66666 into 'result'. */
result = fixtof( itofix (100) / 6);
```

## See Also

***[ftofix](https://linux.die.net/man/3/ftofix)** (3)* , ***[itofix](https://linux.die.net/man/3/itofix)** (3)* , ***[fixtoi](https://linux.die.net/man/3/fixtoi)** (3)* , ***[exfixed](https://linux.die.net/man/3/exfixed)** (3)* , ***[exspline](https://linux.die.net/man/3/exspline)** (3)* , ***[exstars](https://linux.die.net/man/3/exstars)** (3)*