---
title: "fcinitloadconfig(3): load config - Linux man page"
source: "https://linux.die.net/man/3/fcinitloadconfig"
---

# fcinitloadconfig(3) - Linux man page

## Name

FcInitLoadConfig - load configuration

## Synopsis

```
#include <fontconfig.h>

FcConfig * FcInitLoadConfig(void);
 .fi
```

## Description

Loads the default configuration file and returns the resulting configuration. Does not load any font information.

## Version

Fontconfig version 2.8.0