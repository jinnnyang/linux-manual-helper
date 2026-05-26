---
title: "fclangsetdestroy(3): destroy langset object - Linux man page"
source: "https://linux.die.net/man/3/fclangsetdestroy"
---

# fclangsetdestroy(3) - Linux man page

## Name

FcLangSetDestroy - destroy a langset object

## Synopsis

```
#include <fontconfig.h>

void FcLangSetDestroy(FcLangSet *  ls  );
 .fi
```

## Description

**FcLangSetDestroy** destroys a FcLangSet object, freeing all memory associated with it.

## Version

Fontconfig version 2.8.0