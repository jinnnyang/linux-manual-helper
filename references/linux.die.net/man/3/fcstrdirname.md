---
title: "fcstrdirname(3): directory part of filename - Linux man page"
source: "https://linux.die.net/man/3/fcstrdirname"
---

# fcstrdirname(3) - Linux man page

## Name

FcStrDirname - directory part of filename

## Synopsis

```
#include <fontconfig.h>

FcChar8 * FcStrDirname(const FcChar8 *  file  );
 .fi
```

## Description

Returns the directory containing *file* . This is returned in newly allocated storage which should be freed when no longer needed.

## Version

Fontconfig version 2.8.0