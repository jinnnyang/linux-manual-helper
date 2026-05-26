---
title: "fcfontlist(3): fonts - Linux man page"
source: "https://linux.die.net/man/3/fcfontlist"
---

# fcfontlist(3) - Linux man page

## Name

FcFontList - List fonts

## Synopsis

```
#include <fontconfig.h>

FcFontSet * FcFontList(FcConfig *  config  );
(FcPattern *  p  );
(FcObjectSet *  os  );
 .fi
```

## Description

Selects fonts matching *p* , creates patterns from those fonts containing only the objects in *os* and returns the set of unique such patterns. If *config* is NULL, the default configuration is checked to be up to date, and used.

## Version

Fontconfig version 2.8.0

## Referenced By

**[fc-list](https://linux.die.net/man/1/fc-list)** (1)