---
title: "fclangsetequal(3): test for matching langsets - Linux man page"
source: "https://linux.die.net/man/3/fclangsetequal"
---

# fclangsetequal(3) - Linux man page

## Name

FcLangSetEqual - test for matching langsets

## Synopsis

```
#include <fontconfig.h>

FcBool FcLangSetEqual(const FcLangSet *  ls_a  );
(const FcLangSet *  ls_b  );
 .fi
```

## Description

Returns FcTrue if and only if *ls_a* supports precisely the same language and territory combinations as *ls_b* .

## Version

Fontconfig version 2.8.0