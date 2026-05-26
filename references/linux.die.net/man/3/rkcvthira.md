---
title: rkcvthira(3) - Linux man pagetemu
source: "https://linux.die.net/man/3/rkcvthira"
---

# rkcvthira(3) - Linux man page

## Name

`RkCvtHira` - convert double-width katakana to double-width hiragana

## Synopsis

```
#include <canna/RK.h>
int RkCvtHira(dst, maxdst, src, srclen)
unsigned char *dst;
int maxdst;
unsigned char *src;
int srclen;
```

## Description

*RkCvtHira* converts the *srclen* bytes of double-width katakana data to double-width hiragana, starting at the area *src* . A null character in *src* is not interpreted as the end of the string. The conversion result is stored in the area *dst* . Characters that are not subject to conversion are copied as they area. The conversion result is truncated to adjust to character boundaries in the EUC code when its byte length exceeds *maxdst* -1. *dst* is padded with null characters at the end if possible. EUC code is used to represent both *src* and *dst* .

`NULL` can be specified in *dst* . `NULL` overrides the entire conversion result.

## Return Value

This function returns the byte length of the conversion result, or returns `0` if the value of *maxdst* is invalid. '9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener=""> temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEE_3cK5Knr1OZEtibOaidCI&pixel=true) ![https://img.kwcdn.com/product/open/16e9ec8cc4564fe88b60d5c476e6a5a5-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/16e9ec8cc4564fe88b60d5c476e6a5a5-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/local-goods-image-g/transfer/36b46b1b/a9feffa7-974c-4a4e-bde0-c084bf6a704a.png?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/local-goods-image-g/transfer/36b46b1b/a9feffa7-974c-4a4e-bde0-c084bf6a704a.png?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQQWYGNadSxdFilzSIxPFb7h9_wKNdl2tlFwfzDkCJlVTA5ZjamRDIUj4nb_5QTH6k1Sq2b33n2mq84Aqhkv1XWwyFGqw)