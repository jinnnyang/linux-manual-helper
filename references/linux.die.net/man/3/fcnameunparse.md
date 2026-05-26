---
title: fcnameunparse(3) - Linux man page
source: "https://linux.die.net/man/3/fcnameunparse"
---

# fcnameunparse(3) - Linux man page

## Name

FcNameUnparse - Convert a pattern back into a string that can be parsed

## Synopsis

```
#include <fontconfig.h>

FcChar8 * FcNameUnparse(FcPattern *  pat  );
 .fi
```

## Description

Converts the given pattern into the standard text format described above. The return value is not static, but instead refers to newly allocated memory which should be freed by the caller using free().

## Version

Fontconfig version 2.8.0