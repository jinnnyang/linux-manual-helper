---
title: "fcnamegetobjecttype(3): Lookup object type - Linux man page"
source: "https://linux.die.net/man/3/fcnamegetobjecttype"
---

# fcnamegetobjecttype(3) - Linux man page

## Name

FcNameGetObjectType - Lookup an object type

## Synopsis

```
#include <fontconfig.h>

const FcObjectType * FcNameGetObjectType(const char *  object  );
 .fi
```

## Description

Return the object type for the pattern element named *object* .

## Version

Fontconfig version 2.8.0