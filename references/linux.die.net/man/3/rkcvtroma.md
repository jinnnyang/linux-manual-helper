---
title: rkcvtroma(3) - Linux man page
source: "https://linux.die.net/man/3/rkcvtroma"
---

# rkcvtroma(3) - Linux man page

## Name

***RkCvtRoma*** - convert an entire character string from Romaji to kana by iteratively using ***RkMapRoma***

## Synopsis

```
#include <canna/RK.h>
int RkCvtRoma(romaji, dst, maxdst, src, srclen, flags)
struct RkRxDic *romaji;
unsigned char *dst;
int maxdst;
unsigned char *src;
int srclen;
int flags;
```

## Description

*RkCvtRoma* converts an entire *src* character string from Romaji to kana by iteratively using *RkMapRoma* . The parameters are similar to ***[rkmaproma](https://linux.die.net/man/3/rkmaproma)** (3)* , except that *status* is wanting.

## Return Value

This function returns the byte length of the conversion result.

## See Also

***RkMapRoma*** (3)