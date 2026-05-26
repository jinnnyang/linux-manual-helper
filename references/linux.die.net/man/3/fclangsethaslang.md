---
title: fclangsethaslang(3) - Linux man page
source: "https://linux.die.net/man/3/fclangsethaslang"
---

# fclangsethaslang(3) - Linux man page

## Name

FcLangSetHasLang - test langset for language support

## Synopsis

```
#include <fontconfig.h>

FcLangResult FcLangSetHasLang(const FcLangSet *  ls  );
(const FcChar8 *  lang  );
 .fi
```

## Description

**FcLangSetHasLang** checks whether *ls* supports *lang* . If *ls* has a matching language and territory pair, this function returns FcLangEqual. If *ls* has a matching language but differs in which territory that language is for, this function returns FcLangDiffentTerritory. If *ls* has no matching language, this function returns FcLangDifferentLang.

## Version

Fontconfig version 2.8.0