---
title: fcstrsetaddfilename(3) - Linux man page
source: "https://linux.die.net/man/3/fcstrsetaddfilename"
---

# fcstrsetaddfilename(3) - Linux man page

## Name

FcStrSetAddFilename - add a filename to a string set

## Synopsis

```
#include <fontconfig.h>

FcBool FcStrSetAddFilename(FcStrSet *  set  );
(const FcChar8 *  s  );
 .fi
```

## Description

Adds a copy *s* to *set* , The copy is created with FcStrCopyFilename so that leading '~' values are replaced with the value of the HOME environment variable.

## Version

Fontconfig version 2.8.0