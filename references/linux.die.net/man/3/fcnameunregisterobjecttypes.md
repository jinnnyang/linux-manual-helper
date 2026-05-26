---
title: fcnameunregisterobjecttypes(3) - Linux man page
source: "https://linux.die.net/man/3/fcnameunregisterobjecttypes"
---

# fcnameunregisterobjecttypes(3) - Linux man page

## Name

FcNameUnregisterObjectTypes - Unregister object types

## Synopsis

```
#include <fontconfig.h>

FcBool FcNameUnregisterObjectTypes(const FcObjectType *  types  );
(int   ntype  );
 .fi
```

## Description

Unregister *ntype* object types. Returns FcTrue.

## Version

Fontconfig version 2.8.0