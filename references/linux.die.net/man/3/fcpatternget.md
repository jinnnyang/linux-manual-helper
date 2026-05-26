---
title: "fcpatternget(3): Return value from pattern - Linux man page"
source: "https://linux.die.net/man/3/fcpatternget"
---

# fcpatternget(3) - Linux man page

## Name

FcPatternGet - Return a value from a pattern

## Synopsis

```
#include <fontconfig.h>

FcResult FcPatternGet(FcPattern *  p  );
(const char *  object  );
(int   id  );
(FcValue *  v  );
 .fi
```

## Description

Returns in *v* the *id* 'th value associated with the property *object* . The value returned is not a copy, but rather refers to the data stored within the pattern directly. Applications must not free this value.

## Version

Fontconfig version 2.8.0