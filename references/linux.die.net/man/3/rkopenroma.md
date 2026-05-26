---
title: rkopenroma(3) - Linux man page
source: "https://linux.die.net/man/3/rkopenroma"
---

# rkopenroma(3) - Linux man page

## Name

***RkOpenRoma*** - open the dictionary to use for Romaji-kana conversion

## Synopsis

```
#include <canna/RK.h>
struct RkRxDic RkOpenRoma(filename)
char *filename;
```

## Description

Romaji-kana conversion is effected by using a Romaji-kana conversion table created by ***[mkromdic](https://linux.die.net/man/1/mkromdic)** (1)* . *RkOpenRoma* opens this Romaji-kana conversion table. *filename* names the Romaji-kana conversion table file.

## Return Value

This function returns a pointer to the Romaji-kana conversion table if it has successfully been opened; otherwise, it returns ***NULL*** . This pointer must be passed to the Romaji-kana conversion functions.

## See Also

***RkCloseRoma*** (3), ***mkromdic*** (1)

## Referenced By

**[rkcloseroma](https://linux.die.net/man/3/rkcloseroma)** (3), **[rkmapphonogram](https://linux.die.net/man/3/rkmapphonogram)** (3), **[rkmaproma](https://linux.die.net/man/3/rkmaproma)** (3)