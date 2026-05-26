---
title: "fclanggetcharset(3): char map for language - Linux man page"
source: "https://linux.die.net/man/3/fclanggetcharset"
---

# fclanggetcharset(3) - Linux man page

## Name

FcLangGetCharSet - Get character map for a language

## Synopsis

```
#include <fontconfig.h>

const FcCharSet * FcLangGetCharSet(const FcChar8 *  lang  );
 .fi
```

## Description

Returns the FcCharMap for a language.

## Version

Fontconfig version 2.8.0