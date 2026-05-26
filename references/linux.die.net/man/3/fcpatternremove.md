---
title: fcpatternremove(3) - Linux man page
source: "https://linux.die.net/man/3/fcpatternremove"
---

# fcpatternremove(3) - Linux man page

## Name

FcPatternRemove - Remove one object of the specified type from the pattern

## Synopsis

```
#include <fontconfig.h>

FcBool FcPatternRemove(FcPattern *  p  );
(const char *  object  );
(int   id  );
 .fi
```

## Description

Removes the value associated with the property 'object' at position 'id', returning whether the property existed and had a value at that position or not.

## Version

Fontconfig version 2.8.0