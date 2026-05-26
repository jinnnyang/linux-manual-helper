---
title: "fcutf16toucs4(3): convert UTF-16 to UCS4 - Linux man page"
source: "https://linux.die.net/man/3/fcutf16toucs4"
---

# fcutf16toucs4(3) - Linux man page

## Name

FcUtf16ToUcs4 - convert UTF-16 to UCS4

## Synopsis

```
#include <fontconfig.h>

int FcUtf16ToUcs4(FcChar8 *  src  );
(FcEndian   endian  );
(FcChar32 *  dst  );
(int   len  );
 .fi
```

## Description

Converts the next Unicode char from *src* into *dst* and returns the number of bytes containing the char. *src* must be at least *len* bytes long. Bytes of *src* are combined into 16-bit units according to *endian* .

## Version

Fontconfig version 2.8.0