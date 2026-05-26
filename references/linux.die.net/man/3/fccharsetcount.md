---
title: "fccharsetcount(3): Count entries in charset - Linux man page"
source: "https://linux.die.net/man/3/fccharsetcount"
---

# fccharsetcount(3) - Linux man page

## Name

FcCharSetCount - Count entries in a charset

## Synopsis

```
#include <fontconfig.h>

FcChar32 FcCharSetCount(const FcCharSet *  a  );
 .fi
```

## Description

Returns the total number of unicode chars in *a* .

## Version

Fontconfig version 2.8.0