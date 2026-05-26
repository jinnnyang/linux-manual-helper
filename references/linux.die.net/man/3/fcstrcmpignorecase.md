---
title: fcstrcmpignorecase(3) - Linux man page
source: "https://linux.die.net/man/3/fcstrcmpignorecase"
---

# fcstrcmpignorecase(3) - Linux man page

## Name

FcStrCmpIgnoreCase - compare UTF-8 strings ignoring case

## Synopsis

```
#include <fontconfig.h>

int FcStrCmpIgnoreCase(const FcChar8 *  s1  );
(const FcChar8 *  s2  );
 .fi
```

## Description

Returns the usual <0, 0, >0 result of comparing *s1* and *s2* . This test is case-insensitive for all proper UTF-8 encoded strings.

## Version

Fontconfig version 2.8.0