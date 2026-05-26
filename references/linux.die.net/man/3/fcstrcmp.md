---
title: "fcstrcmp(3): compare UTF-8 strings - Linux man page"
source: "https://linux.die.net/man/3/fcstrcmp"
---

# fcstrcmp(3) - Linux man page

## Name

FcStrCmp - compare UTF-8 strings

## Synopsis

```
#include <fontconfig.h>

int FcStrCmp(const FcChar8 *  s1  );
(const FcChar8 *  s2  );
 .fi
```

## Description

Returns the usual <0, 0, >0 result of comparing *s1* and *s2* .

## Version

Fontconfig version 2.8.0