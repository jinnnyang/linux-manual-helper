---
title: "fcpatternprint(3): Print pattern for debugging - Linux man page"
source: "https://linux.die.net/man/3/fcpatternprint"
---

# fcpatternprint(3) - Linux man page

## Name

FcPatternPrint - Print a pattern for debugging

## Synopsis

```
#include <fontconfig.h>

void FcPatternPrint(const FcPattern *  p  );
 .fi
```

## Description

Prints an easily readable version of the pattern to stdout. There is no provision for reparsing data in this format, it's just for diagnostics and debugging.

## Version

Fontconfig version 2.8.0