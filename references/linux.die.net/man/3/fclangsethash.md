---
title: "fclangsethash(3): return hash value for langset - Linux man page"
source: "https://linux.die.net/man/3/fclangsethash"
---

# fclangsethash(3) - Linux man page

## Name

FcLangSetHash - return a hash value for a langset

## Synopsis

```
#include <fontconfig.h>

FcChar32 FcLangSetHash(const FcLangSet *  ls  );
 .fi
```

## Description

This function returns a value which depends solely on the languages supported by *ls* . Any language which equals *ls* will have the same result from **FcLangSetHash** . However, two langsets with the same hash value may not be equal.

## Version

Fontconfig version 2.8.0