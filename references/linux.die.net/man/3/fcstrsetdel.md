---
title: "fcstrsetdel(3): delete from string set - Linux man page"
source: "https://linux.die.net/man/3/fcstrsetdel"
---

# fcstrsetdel(3) - Linux man page

## Name

FcStrSetDel - delete from a string set

## Synopsis

```
#include <fontconfig.h>

FcBool FcStrSetDel(FcStrSet *  set  );
(const FcChar8 *  s  );
 .fi
```

## Description

Removes *s* from *set* , returning FcTrue if *s* was a member else FcFalse.

## Version

Fontconfig version 2.8.0