---
title: "fcstrbasename(3): last component of filename - Linux man page"
source: "https://linux.die.net/man/3/fcstrbasename"
---

# fcstrbasename(3) - Linux man page

## Name

FcStrBasename - last component of filename

## Synopsis

```
#include <fontconfig.h>

FcChar8 * FcStrBasename(const FcChar8 *  file  );
 .fi
```

## Description

Returns the filename of *file* stripped of any leading directory names. This is returned in newly allocated storage which should be freed when no longer needed.

## Version

Fontconfig version 2.8.0