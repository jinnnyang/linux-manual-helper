---
title: fcfontsetprint(3) - Linux man page
source: "https://linux.die.net/man/3/fcfontsetprint"
---

# fcfontsetprint(3) - Linux man page

## Name

FcFontSetPrint - Print a set of patterns to stdout

## Synopsis

```
#include <fontconfig.h>

void FcFontSetPrint(FcFontSet *  set  );
 .fi
```

## Description

This function is useful for diagnosing font related issues, printing the complete contents of every pattern in *set* . The format of the output is designed to be of help to users and developers, and may change at any time.

## Version

Fontconfig version 2.8.0