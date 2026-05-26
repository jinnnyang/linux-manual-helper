---
title: "fcutf8len(3): count UTF-8 encoded chars - Linux man page"
source: "https://linux.die.net/man/3/fcutf8len"
---

# fcutf8len(3) - Linux man page

## Name

FcUtf8Len - count UTF-8 encoded chars

## Synopsis

```
#include <fontconfig.h>

FcBool FcUtf8Len(FcChar8 *  src  );
(int   len  );
(int *  nchar  );
(int *  wchar  );
 .fi
```

## Description

Counts the number of Unicode chars in *len* bytes of *src* . Places that count in *nchar* . *wchar* contains 1, 2 or 4 depending on the number of bytes needed to hold the largest unicode char counted. The return value indicates whether *src* is a well-formed UTF8 string.

## Version

Fontconfig version 2.8.0