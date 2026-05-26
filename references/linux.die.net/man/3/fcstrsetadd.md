---
title: "fcstrsetadd(3): add to string set - Linux man page"
source: "https://linux.die.net/man/3/fcstrsetadd"
---

# fcstrsetadd(3) - Linux man page

## Name

FcStrSetAdd - add to a string set

## Synopsis

```
#include <fontconfig.h>

FcBool FcStrSetAdd(FcStrSet *  set  );
(const FcChar8 *  s  );
 .fi
```

## Description

Adds a copy of *s* to *set* .

## Version

Fontconfig version 2.8.0