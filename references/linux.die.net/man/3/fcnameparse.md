---
title: "fcnameparse(3): Parse pattern string - Linux man page"
source: "https://linux.die.net/man/3/fcnameparse"
---

# fcnameparse(3) - Linux man page

## Name

FcNameParse - Parse a pattern string

## Synopsis

```
#include <fontconfig.h>

FcPattern * FcNameParse(const FcChar8 *  name  );
 .fi
```

## Description

Converts *name* from the standard text format described above into a pattern.

## Version

Fontconfig version 2.8.0