---
title: fcstrdowncase(3) - Linux man page
source: "https://linux.die.net/man/3/fcstrdowncase"
---

# fcstrdowncase(3) - Linux man page

## Name

FcStrDowncase - create a lower case translation of a string

## Synopsis

```
#include <fontconfig.h>

FcChar8 * FcStrDowncase(const FcChar8 *  s  );
 .fi
```

## Description

Allocates memory, copies *s* , converting upper case letters to lower case and returns the allocated buffer.

## Version

Fontconfig version 2.8.0