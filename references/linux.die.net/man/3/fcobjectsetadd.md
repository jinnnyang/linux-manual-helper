---
title: "fcobjectsetadd(3): Add to object set - Linux man page"
source: "https://linux.die.net/man/3/fcobjectsetadd"
---

# fcobjectsetadd(3) - Linux man page

## Name

FcObjectSetAdd - Add to an object set

## Synopsis

```
#include <fontconfig.h>

FcBool FcObjectSetAdd(FcObjectSet *  os  );
(const char *  object  );
 .fi
```

## Description

Adds a proprety name to the set. Returns FcFalse if the property name cannot be inserted into the set (due to allocation failure). Otherwise returns FcTrue.

## Version

Fontconfig version 2.8.0