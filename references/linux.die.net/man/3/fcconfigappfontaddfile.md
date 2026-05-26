---
title: fcconfigappfontaddfile(3) - Linux man page
source: "https://linux.die.net/man/3/fcconfigappfontaddfile"
---

# fcconfigappfontaddfile(3) - Linux man page

## Name

FcConfigAppFontAddFile - Add font file to font database

## Synopsis

```
#include <fontconfig.h>

FcBool FcConfigAppFontAddFile(FcConfig *  config  );
(const FcChar8 *  file  );
 .fi
```

## Description

Adds an application-specific font to the configuration. Returns FcFalse if the fonts cannot be added (due to allocation failure). Otherwise returns FcTrue. If *config* is NULL, the current configuration is used.

## Version

Fontconfig version 2.8.0