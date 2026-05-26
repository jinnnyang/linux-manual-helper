---
title: "fccharsetsubtract(3): Subtract charsets - Linux man page"
source: "https://linux.die.net/man/3/fccharsetsubtract"
---

# fccharsetsubtract(3) - Linux man page

## Name

FcCharSetSubtract - Subtract charsets

## Synopsis

```
#include <fontconfig.h>

FcCharSet * FcCharSetSubtract(const FcCharSet *  a  );
(const FcCharSet *  b  );
 .fi
```

## Description

Returns a set including only those chars found in *a* but not *b* .

## Version

Fontconfig version 2.8.0