---
title: "rkendbun(3): terminate kana-kanji conversion - Linux man page"
source: "https://linux.die.net/man/3/rkendbun"
---

# rkendbun(3) - Linux man page

## Name

***RkEndBun*** - terminate kana-kanji conversion

## Synopsis

```
#include <canna/RK.h>
int RkEndBun(cxnum, mode)
int cxnum;
int mode;
```

## Description

*RkEndBun* releases the area that has been used for kana-kanji conversion. *mode* is a flag that specifies whether to enable learning on the basis of the conversion result. A value of ***1*** enables learning with reference to the current candidate.

## See Also

***RkBgnBun*** (3)

## Referenced By

**[rkbgnbun](https://linux.die.net/man/3/rkbgnbun)** (3)