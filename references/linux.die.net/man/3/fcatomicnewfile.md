---
title: fcatomicnewfile(3) - Linux man page
source: "https://linux.die.net/man/3/fcatomicnewfile"
---

# fcatomicnewfile(3) - Linux man page

## Name

FcAtomicNewFile - return new temporary file name

## Synopsis

```
#include <fontconfig.h>

FcChar8 * FcAtomicNewFile(FcAtomic *  atomic  );
 .fi
```

## Description

Returns the filename for writing a new version of the file referenced by *atomic* .

## Version

Fontconfig version 2.8.0