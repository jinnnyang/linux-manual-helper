---
title: fclangsetcontains(3) - Linux man page
source: "https://linux.die.net/man/3/fclangsetcontains"
---

# fclangsetcontains(3) - Linux man page

## Name

FcLangSetContains - check langset subset relation

## Synopsis

```
#include <fontconfig.h>

FcBool FcLangSetContains(const FcLangSet *  ls_a  );
(const FcLangSet *  ls_b  );
 .fi
```

## Description

**FcLangSetContains** returns FcTrue if *ls_a* contains every language in *ls_b* . *ls_a* will 'contain' a language from *ls_b* if *ls_a* has exactly the language, or either the language or *ls_a* has no territory.

## Version

Fontconfig version 2.8.0