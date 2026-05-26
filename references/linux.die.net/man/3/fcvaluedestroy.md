---
title: "fcvaluedestroy(3): Free value - Linux man page"
source: "https://linux.die.net/man/3/fcvaluedestroy"
---

# fcvaluedestroy(3) - Linux man page

## Name

FcValueDestroy - Free a value

## Synopsis

```
#include <fontconfig.h>

void FcValueDestroy(FcValue   v  );
 .fi
```

## Description

Frees any memory referenced by *v* . Values of type FcTypeString, FcTypeMatrix and FcTypeCharSet reference memory, the other types do not.

## Version

Fontconfig version 2.8.0