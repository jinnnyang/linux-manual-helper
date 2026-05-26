---
title: fcpatternreference(3) - Linux man page
source: "https://linux.die.net/man/3/fcpatternreference"
---

# fcpatternreference(3) - Linux man page

## Name

FcPatternReference - Increment pattern reference count

## Synopsis

```
#include <fontconfig.h>

void FcPatternReference(FcPattern *  p  );
 .fi
```

## Description

Add another reference to *p* . Patterns are freed only when the reference count reaches zero.

## Version

Fontconfig version 2.8.0