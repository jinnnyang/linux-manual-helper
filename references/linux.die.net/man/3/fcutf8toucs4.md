---
title: "fcutf8toucs4(3): convert UTF-8 to UCS4 - Linux man page"
source: "https://linux.die.net/man/3/fcutf8toucs4"
---

# fcutf8toucs4(3) - Linux man page

## Name

FcUtf8ToUcs4 - convert UTF-8 to UCS4

## Synopsis

```
#include <fontconfig.h>

int FcUtf8ToUcs4(FcChar8 *  src  );
(FcChar32 *  dst  );
(int   len  );
 .fi
```

## Description

Converts the next Unicode char from *src* into *dst* and returns the number of bytes containing the char. *src* must be at least *len* bytes long.

## Version

Fontconfig version 2.8.0