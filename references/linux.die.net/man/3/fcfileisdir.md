---
title: "fcfileisdir(3): check whether file is directory - Linux man page"
source: "https://linux.die.net/man/3/fcfileisdir"
---

# fcfileisdir(3) - Linux man page

## Name

FcFileIsDir - check whether a file is a directory

## Synopsis

```
#include <fontconfig.h>

FcBool FcFileIsDir(const FcChar8 *  file  );
 .fi
```

## Description

Returns FcTrue if *file* is a directory, otherwise returns FcFalse.

## Version

Fontconfig version 2.8.0