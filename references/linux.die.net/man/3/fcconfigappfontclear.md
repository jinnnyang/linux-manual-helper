---
title: fcconfigappfontclear(3) - Linux man page
source: "https://linux.die.net/man/3/fcconfigappfontclear"
---

# fcconfigappfontclear(3) - Linux man page

## Name

FcConfigAppFontClear - Remove all app fonts from font database

## Synopsis

```
#include <fontconfig.h>

void FcConfigAppFontClear(FcConfig *  config  );
 .fi
```

## Description

Clears the set of application-specific fonts. If *config* is NULL, the current configuration is used.

## Version

Fontconfig version 2.8.0