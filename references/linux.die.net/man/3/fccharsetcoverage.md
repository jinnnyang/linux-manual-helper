---
title: fccharsetcoverage(3) - Linux man page
source: "https://linux.die.net/man/3/fccharsetcoverage"
---

# fccharsetcoverage(3) - Linux man page

## Name

FcCharSetCoverage - DEPRECATED return coverage for a Unicode page

## Synopsis

```
#include <fontconfig.h>

FcChar32 FcCharSetCoverage(const FcCharSet *  a  );
(FcChar32  page  );
(FcChar32[8]  result  );
 .fi
```

## Description

DEPRECATED This function returns a bitmask in *result* which indicates which code points in *page* are included in *a* . **FcCharSetCoverage** returns the next page in the charset which has any coverage.

## Version

Fontconfig version 2.8.0