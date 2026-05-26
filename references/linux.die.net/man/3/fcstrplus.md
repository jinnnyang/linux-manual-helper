---
title: "fcstrplus(3): concatenate two strings - Linux man page"
source: "https://linux.die.net/man/3/fcstrplus"
---

# fcstrplus(3) - Linux man page

## Name

FcStrPlus - concatenate two strings

## Synopsis

```
#include <fontconfig.h>

FcChar8 * FcStrPlus(const FcChar8 *  s1  );
(const FcChar8 *  s2  );
 .fi
```

## Description

This function allocates new storage and places the concatenation of *s1* and *s2* there, returning the new string.

## Version

Fontconfig version 2.8.0