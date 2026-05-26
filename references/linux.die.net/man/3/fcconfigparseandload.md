---
title: "fcconfigparseandload(3): load config file - Linux man page"
source: "https://linux.die.net/man/3/fcconfigparseandload"
---

# fcconfigparseandload(3) - Linux man page

## Name

FcConfigParseAndLoad - load a configuration file

## Synopsis

```
#include <fontconfig.h>

FcBool FcConfigParseAndLoad(FcConfig *  config  );
(const FcChar8 *  file  );
(FcBool   complain  );
 .fi
```

## Description

Walks the configuration in 'file' and constructs the internal representation in 'config'. Any include files referenced from within 'file' will be loaded and parsed. If 'complain' is FcFalse, no warning will be displayed if 'file' does not exist. Error and warning messages will be output to stderr. Returns FcFalse if some error occurred while loading the file, either a parse error, semantic error or allocation failure. Otherwise returns FcTrue.

## Version

Fontconfig version 2.8.0