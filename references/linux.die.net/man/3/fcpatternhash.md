---
title: "fcpatternhash(3): Compute pattern hash value - Linux man page"
source: "https://linux.die.net/man/3/fcpatternhash"
---

# fcpatternhash(3) - Linux man page

## Name

FcPatternHash - Compute a pattern hash value

## Synopsis

```
#include <fontconfig.h>

FcChar32 FcPatternHash(const FcPattern *  p  );
 .fi
```

## Description

Returns a 32-bit number which is the same for any two patterns which are equal.

## Version

Fontconfig version 2.8.0