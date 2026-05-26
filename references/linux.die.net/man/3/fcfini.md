---
title: "fcfini(3): finalize fonconfig library - Linux man page"
source: "https://linux.die.net/man/3/fcfini"
---

# fcfini(3) - Linux man page

## Name

FcFini - finalize fonconfig library

## Synopsis

```
#include <fontconfig.h>

void FcFini(void);
 .fi
```

## Description

Frees all data structures allocated by previous calls to fontconfig functions. Fontconfig returns to an uninitialized state, requiring a new call to one of the FcInit functions before any other fontconfig function may be called.

## Version

Fontconfig version 2.8.0