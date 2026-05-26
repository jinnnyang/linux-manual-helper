---
title: "fcconfiggetfonts(3): config font set - Linux man page"
source: "https://linux.die.net/man/3/fcconfiggetfonts"
---

# fcconfiggetfonts(3) - Linux man page

## Name

FcConfigGetFonts - Get config font set

## Synopsis

```
#include <fontconfig.h>

FcFontSet * FcConfigGetFonts(FcConfig *  config  );
(FcSetName   set  );
 .fi
```

## Description

Returns one of the two sets of fonts from the configuration as specified by *set* . This font set is owned by the library and must not be modified or freed. If *config* is NULL, the current configuration is used.

## Version

Fontconfig version 2.8.0