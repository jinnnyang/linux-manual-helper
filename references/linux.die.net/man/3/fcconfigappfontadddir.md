---
title: fcconfigappfontadddir(3) - Linux man page
source: "https://linux.die.net/man/3/fcconfigappfontadddir"
---

# fcconfigappfontadddir(3) - Linux man page

## Name

FcConfigAppFontAddDir - Add fonts from directory to font database

## Synopsis

```
#include <fontconfig.h>

FcBool FcConfigAppFontAddDir(FcConfig *  config  );
(const FcChar8 *  dir  );
 .fi
```

## Description

Scans the specified directory for fonts, adding each one found to the application-specific set of fonts. Returns FcFalse if the fonts cannot be added (due to allocation failure). Otherwise returns FcTrue. If *config* is NULL, the current configuration is used.

## Version

Fontconfig version 2.8.0