---
title: fclangsetgetlangs(3) - Linux man page
source: "https://linux.die.net/man/3/fclangsetgetlangs"
---

# fclangsetgetlangs(3) - Linux man page

## Name

FcLangSetGetLangs - get the list of languages in the langset

## Synopsis

```
#include <fontconfig.h>

FcStrSet * FcLangSetGetLangs(const FcLangSet *  ls  );
 .fi
```

## Description

Returns a string set of all languages in *langset* .

## Version

Fontconfig version 2.8.0