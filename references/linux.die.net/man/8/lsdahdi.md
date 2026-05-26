---
title: lsdahdi(8) - Linux man pagetemu
source: "https://linux.die.net/man/8/lsdahdi"
---

# lsdahdi(8) - Linux man page

## Name

lsdahdi - List all dahdi channels with their types and spans.

## Synopsis

lsdahdi

## Description

Example output:

```
### Span  1: WCTDM/0 "Wildcard TDM400P REV E/F Board 1"
  1 FXO        FXOLS      (In use)
  2 FXS        FXSKS
  3 FXS        FXSKS
  4 FXS        FXSKS
### Span  2: XBUS-00/XPD-00 "Xorcom XPD #00/00: FXO"
  5 FXO        FXSKS      (In use)
  6 FXO        FXSKS      (In use) (no pcm)
  7 FXO        FXSKS      (In use) (no pcm)
  8 FXO        FXSKS      (In use) (no pcm)
  9 FXO        FXSKS      (In use) (no pcm)
 10 FXO        FXSKS      (In use) (no pcm)
 11 FXO        FXSKS      (In use) (no pcm)
 12 FXO        FXSKS      (In use) (no pcm)
### Span  3: XBUS-00/XPD-10 "Xorcom XPD #00/10: FXO"
 13 FXO        FXSKS      (In use) (no pcm)
 14 FXO        FXSKS      (In use) (no pcm)
 15 FXO        FXSKS      (In use) (no pcm)
 16 FXO        FXSKS      (In use) (no pcm)
 17 FXO        FXSKS      (In use) (no pcm)
 18 FXO        FXSKS      (In use) (no pcm)
 19 FXO        FXSKS      (In use) (no pcm)
 20 FXO        FXSKS      (In use) (no pcm)

...

### Span  6: XBUS-01/XPD-00 "Xorcom XPD #01/00: FXS"
 37 FXS        FXOLS      (In use)
 38 FXS        FXOLS      (In use) (no pcm)
 39 FXS        FXOLS      (In use) (no pcm)
 40 FXS        FXOLS      (In use) (no pcm)
 41 FXS        FXOLS      (In use) (no pcm)
 42 FXS        FXOLS      (In use) (no pcm)
 43 FXS        FXOLS      (In use) (no pcm)
 44 FXS        FXOLS      (In use) (no pcm)
 45 Output     FXOLS      (In use) (no pcm)
 46 Output     FXOLS      (In use) (no pcm)
 47 Input      FXOLS      (In use) (no pcm)
 48 Input      FXOLS      (In use) (no pcm)
 49 Input      FXOLS      (In use) (no pcm)
 50 Input      FXOLS      (In use) (no pcm)
```

The first column is the type of the channel (port, for an analog device) and the second one is the signalling (if set).

## Files

lsdahdi is a somewhat glorified 'cat /proc/dahdi/*' . Unlike that command, it sorts the spans with the proper order. It also formats the output slightly differently.

## Referenced By

**[dahdi_registration](https://linux.die.net/man/8/dahdi_registration)** (8) '9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener=""> temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEDoQwXoGgvMp8G6nyotONUo&pixel=true) ![https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/eee281798acc4c1fb6d70ffaadee2ecc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/eee281798acc4c1fb6d70ffaadee2ecc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/c84834c6f1d14225a523f0c445680b03-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/c84834c6f1d14225a523f0c445680b03-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/875a47d7-7ac5-4aad-89d6-c6bc3af112d9.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/875a47d7-7ac5-4aad-89d6-c6bc3af112d9.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaS15lnA1RIMpgQQoSqhnNnuSFf9UO7c5g0HMTyks13q1Jyi5gCqcL5WqbZJhKbYkqHwPG_i71bGNpv76d5KHE5RcQyjlQ)