---
title: "fcinitreinitialize(3): re-initialize library - Linux man page"
source: "https://linux.die.net/man/3/fcinitreinitialize"
---

# fcinitreinitialize(3) - Linux man page

## Name

FcInitReinitialize - re-initialize library

## Synopsis

```
#include <fontconfig.h>

FcBool FcInitReinitialize(void);
 .fi
```

## Description

Forces the default configuration file to be reloaded and resets the default configuration. Returns FcFalse if the configuration cannot be reloaded (due to config file errors, allocation failures or other issues) and leaves the existing configuration unchanged. Otherwise returns FcTrue.

## Version

Fontconfig version 2.8.0