---
title: "fccharsetequal(3): Compare two charsets - Linux man page"
source: "https://linux.die.net/man/3/fccharsetequal"
---

# fccharsetequal(3) - Linux man page

## Name

FcCharSetEqual - Compare two charsets

## Synopsis

```
#include <fontconfig.h>

FcBool FcCharSetEqual(const FcCharSet *  a  );
(const FcCharSet *  b  );
 .fi
```

## Description

Returns whether *a* and *b* contain the same set of unicode chars.

## Version

Fontconfig version 2.8.0