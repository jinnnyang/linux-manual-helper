---
title: fixtoi(3) - Linux man page
source: "https://linux.die.net/man/3/fixtoi"
---

# fixtoi(3) - Linux man page

## Name

fixtoi - Converts a fixed point to integer with rounding. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**int fixtoi(fixed x);**

## Description

Converts fixed point to integer, rounding as required to the nearest integer. Example:

```
int result;
/* This will put 33 into 'result'. */
result = fixtoi( itofix (100) / 3);
/* But this will round up to 17. */
result = fixtoi( itofix (100) / 6);
```

## See Also

***[itofix](https://linux.die.net/man/3/itofix)** (3)* , ***[ftofix](https://linux.die.net/man/3/ftofix)** (3)* , ***[fixtof](https://linux.die.net/man/3/fixtof)** (3)* , ***[fixfloor](https://linux.die.net/man/3/fixfloor)** (3)* , ***[fixceil](https://linux.die.net/man/3/fixceil)** (3)* , ***[ex12bit](https://linux.die.net/man/3/ex12bit)** (3)* , ***[ex3buf](https://linux.die.net/man/3/ex3buf)** (3)* , ***[ex3d](https://linux.die.net/man/3/ex3d)** (3)* , ***[exblend](https://linux.die.net/man/3/exblend)** (3)* , ***[excustom](https://linux.die.net/man/3/excustom)** (3)* , ***[exlights](https://linux.die.net/man/3/exlights)** (3)* , ***[exspline](https://linux.die.net/man/3/exspline)** (3)* , ***[exstars](https://linux.die.net/man/3/exstars)** (3)* , ***[exupdate](https://linux.die.net/man/3/exupdate)** (3)*