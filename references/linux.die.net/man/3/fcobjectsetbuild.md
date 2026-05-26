---
title: "fcobjectsetbuild(3): Build object set from args - Linux man page"
source: "https://linux.die.net/man/3/fcobjectsetbuild"
---

# fcobjectsetbuild(3) - Linux man page

## Name

FcObjectSetBuild, FcObjectSetVaBuild, FcObjectSetVapBuild - Build object set from args

## Synopsis

```
#include <fontconfig.h>

FcObjectSet * FcObjectSetBuild(const char *  first  );
(...);

FcObjectSet * FcObjectSetVaBuild(const char *  first  );
(va_list   va  );

void FcObjectSetVapBuild(FcObjectSet *  result  );
(const char *  first  );
(va_list   va  );
 .fi
```

## Description

These build an object set from a null-terminated list of property names. FcObjectSetVapBuild is a macro version of FcObjectSetVaBuild which returns the result in the *result* variable directly.

## Version

Fontconfig version 2.8.0