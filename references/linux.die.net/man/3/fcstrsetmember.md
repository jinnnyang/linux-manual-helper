---
title: "fcstrsetmember(3): check set for membership - Linux man page"
source: "https://linux.die.net/man/3/fcstrsetmember"
---

# fcstrsetmember(3) - Linux man page

## Name

FcStrSetMember - check set for membership

## Synopsis

```
#include <fontconfig.h>

FcBool FcStrSetMember(FcStrSet *  set  );
(const FcChar8 *  s  );
 .fi
```

## Description

Returns whether *s* is a member of *set* .

## Version

Fontconfig version 2.8.0