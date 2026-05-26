---
title: fcfontsetsortdestroy(3) - Linux man page
source: "https://linux.die.net/man/3/fcfontsetsortdestroy"
---

# fcfontsetsortdestroy(3) - Linux man page

## Name

FcFontSetSortDestroy - DEPRECATED destroy a font set

## Synopsis

```
#include <fontconfig.h>

FcFontSetSortDestroy(FcFontSet *  set  );
 .fi
```

## Description

This function is DEPRECATED. **FcFontSetSortDestroy** destroys *set* by calling **FcFontSetDestroy** . Applications should use **FcFontSetDestroy** directly instead.

## Version

Fontconfig version 2.8.0