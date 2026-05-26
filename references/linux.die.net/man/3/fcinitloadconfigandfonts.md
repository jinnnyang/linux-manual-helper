---
title: fcinitloadconfigandfonts(3) - Linux man page
source: "https://linux.die.net/man/3/fcinitloadconfigandfonts"
---

# fcinitloadconfigandfonts(3) - Linux man page

## Name

FcInitLoadConfigAndFonts - load configuration and font data

## Synopsis

```
#include <fontconfig.h>

FcConfig * FcInitLoadConfigAndFonts(void);
 .fi
```

## Description

Loads the default configuration file and builds information about the available fonts. Returns the resulting configuration.

## Version

Fontconfig version 2.8.0