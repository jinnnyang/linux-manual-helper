---
title: fccharsetissubset(3) - Linux man page
source: "https://linux.die.net/man/3/fccharsetissubset"
---

# fccharsetissubset(3) - Linux man page

## Name

FcCharSetIsSubset - Test for charset inclusion

## Synopsis

```
#include <fontconfig.h>

FcBool FcCharSetIsSubset(const FcCharSet *  a  );
(const FcCharSet *  b  );
 .fi
```

## Description

Returns whether *a* is a subset of *b* .

## Version

Fontconfig version 2.8.0