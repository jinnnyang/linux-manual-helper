---
title: "fcpatternequal(3): Compare patterns - Linux man page"
source: "https://linux.die.net/man/3/fcpatternequal"
---

# fcpatternequal(3) - Linux man page

## Name

FcPatternEqual - Compare patterns

## Synopsis

```
#include <fontconfig.h>

FcBool FcPatternEqual(const FcPattern *  pa  );
(const FcPattern *  pb  );
 .fi
```

## Description

Returns whether *pa* and *pb* are exactly alike.

## Version

Fontconfig version 2.8.0