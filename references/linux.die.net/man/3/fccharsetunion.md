---
title: "fccharsetunion(3): Add charsets - Linux man page"
source: "https://linux.die.net/man/3/fccharsetunion"
---

# fccharsetunion(3) - Linux man page

## Name

FcCharSetUnion - Add charsets

## Synopsis

```
#include <fontconfig.h>

FcCharSet * FcCharSetUnion(const FcCharSet *  a  );
(const FcCharSet *  b  );
 .fi
```

## Description

Returns a set including only those chars found in either *a* or *b* .

## Version

Fontconfig version 2.8.0