---
title: frysk-fcpatternget-type(3) - Linux man pagetemu
source: "https://linux.die.net/man/3/frysk-fcpatternget-type"
---

# frysk-fcpatternget-type(3) - Linux man page

## Name

FcPatternGetInteger, FcPatternGetDouble, FcPatternGetString, FcPatternGetMatrix, FcPatternGetCharSet, FcPatternGetBool - Return a typed value from a pattern

## Synopsis

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEMX6CW1f2ZiwuCIfPrdsX5I&pixel=true) ![https://img.kwcdn.com/product/open/35e1f56df51e4f84ae13d795f99fc90b-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/35e1f56df51e4f84ae13d795f99fc90b-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/6861dde8-c473-4a54-a17a-592e4f9f9318.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/6861dde8-c473-4a54-a17a-592e4f9f9318.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/4c1268c84b23425e959dbdff97d95f85-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/4c1268c84b23425e959dbdff97d95f85-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSxvQsKB3HTiv4iJuoui5quS0LrjglXWatvUEYCHyXqZeo_NtagVxIv9k6OGBuLSWRduzVrJytrxhwZIBxN7-cGz2pLVA)

**#include <fontconfig.h>**

FcResult FcPatternGetInteger (FcPattern * *p **, const char * *object **, int *n **, int * *i **);************

FcResult FcPatternGetDouble (FcPattern * *p **, const char * *object **, int *n **, double * *d **);************

FcResult FcPatternGetString (FcPattern * *p **, const char * *object **, int *n **, char **const *s **);************

FcResult FcPatternGetMatrix (FcPattern * *p **, const char * *object **, int *n **, FcMatrix ** *s **);************

FcResult FcPatternGetCharSet (FcPattern * *p **, const char * *object **, int *n **, FcCharSet ** *c **);************

FcResult FcPatternGetBool (FcPattern * *p **, const char * *object **, int *n **, FcBool * *b **);************

## Description

These are convenience functions that call FcPatternGet and verify that the returned data is of the expected type. They return FcResultTypeMismatch if this is not the case. Note that these (like FcPatternGet) do not make a copy of any data structure referenced by the return value. Use these in preference to FcPatternGet to provide compile-time typechecking.

## Version

Fontconfig version 2.4.2