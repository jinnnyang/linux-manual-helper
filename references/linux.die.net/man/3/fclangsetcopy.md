---
title: "fclangsetcopy(3): copy langset object - Linux man page"
source: "https://linux.die.net/man/3/fclangsetcopy"
---

# fclangsetcopy(3) - Linux man page

## Name

FcLangSetCopy - copy a langset object

## Synopsis

```
#include <fontconfig.h>

FcLangSet * FcLangSetCopy(const FcLangSet *  ls  );
 .fi
```

## Description

**FcLangSetCopy** creates a new FcLangSet object and populates it with the contents of *ls* .

## Version

Fontconfig version 2.8.0