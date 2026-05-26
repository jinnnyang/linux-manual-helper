---
title: "fcstrfree(3): free string - Linux man page"
source: "https://linux.die.net/man/3/fcstrfree"
---

# fcstrfree(3) - Linux man page

## Name

FcStrFree - free a string

## Synopsis

```
#include <fontconfig.h>

void FcStrFree(FcChar8 *  s  );
 .fi
```

## Description

This is just a wrapper around **[free](https://linux.die.net/man/3/free)** (3) which helps track memory usage of strings within the fontconfig library.

## Version

Fontconfig version 2.8.0