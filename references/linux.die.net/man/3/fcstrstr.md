---
title: "fcstrstr(3): locate UTF-8 substring - Linux man page"
source: "https://linux.die.net/man/3/fcstrstr"
---

# fcstrstr(3) - Linux man page

## Name

FcStrStr - locate UTF-8 substring

## Synopsis

```
#include <fontconfig.h>

FcChar8 * FcStrStr(const FcChar8 *  s1  );
(const FcChar8 *  s2  );
 .fi
```

## Description

Returns the location of *s2* in *s1* . Returns NULL if *s2* is not present in *s1* . This test will operate properly with UTF8 encoded strings.

## Version

Fontconfig version 2.8.0