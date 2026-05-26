---
title: "fccharsetintersect(3): Intersect charsets - Linux man page"
source: "https://linux.die.net/man/3/fccharsetintersect"
---

# fccharsetintersect(3) - Linux man page

## Name

FcCharSetIntersect - Intersect charsets

## Synopsis

```
#include <fontconfig.h>

FcCharSet * FcCharSetIntersect(const FcCharSet *  a  );
(const FcCharSet *  b  );
 .fi
```

## Description

Returns a set including only those chars found in both *a* and *b* .

## Version

Fontconfig version 2.8.0