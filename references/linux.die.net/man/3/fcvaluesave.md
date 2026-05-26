---
title: "fcvaluesave(3): Copy value - Linux man page"
source: "https://linux.die.net/man/3/fcvaluesave"
---

# fcvaluesave(3) - Linux man page

## Name

FcValueSave - Copy a value

## Synopsis

```
#include <fontconfig.h>

FcValue FcValueSave(FcValue   v  );
 .fi
```

## Description

Returns a copy of *v* duplicating any object referenced by it so that *v* may be safely destroyed without harming the new value.

## Version

Fontconfig version 2.8.0