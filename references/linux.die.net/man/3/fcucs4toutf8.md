---
title: "fcucs4toutf8(3): convert UCS4 to UTF-8 - Linux man page"
source: "https://linux.die.net/man/3/fcucs4toutf8"
---

# fcucs4toutf8(3) - Linux man page

## Name

FcUcs4ToUtf8 - convert UCS4 to UTF-8

## Synopsis

```
#include <fontconfig.h>

int FcUcs4ToUtf8(FcChar32   src  );
(FcChar8   dst[FC_UTF8_MAX_LEN]  );
 .fi
```

## Description

Converts the Unicode char from *src* into *dst* and returns the number of bytes needed to encode the char.

## Version

Fontconfig version 2.8.0