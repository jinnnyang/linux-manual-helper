---
title: "fccharsetdestroy(3): Destroy char set - Linux man page"
source: "https://linux.die.net/man/3/fccharsetdestroy"
---

# fccharsetdestroy(3) - Linux man page

## Name

FcCharSetDestroy - Destroy a character set

## Synopsis

```
#include <fontconfig.h>

void FcCharSetDestroy(FcCharSet *  fcs  );
 .fi
```

## Description

**FcCharSetDestroy** decrements the reference count *fcs* . If the reference count becomes zero, all memory referenced is freed.

## Version

Fontconfig version 2.8.0