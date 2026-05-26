---
title: "fribidi_get_joining_type(3): char joining type - Linux man pagetemutemu"
source: "https://linux.die.net/man/3/fribidi_get_joining_type"
---

# fribidi_get_joining_type(3) - Linux man page

## Name

fribidi_get_joining_type - get character joining type

## Synopsis

**#include <fribidi.h>**

**FriBidiJoiningType fribidi_get_joining_type(FriBidiChar ch);**

## Parameters

**FriBidiChar ch**

: Input character.

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEO4CpNwwYGpoGl-1cDyGF4w&pixel=true) ![https://img.kwcdn.com/product/open/35e1f56df51e4f84ae13d795f99fc90b-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/35e1f56df51e4f84ae13d795f99fc90b-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/c160090cb29c4497860f7509f76bee4f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/c160090cb29c4497860f7509f76bee4f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/6861dde8-c473-4a54-a17a-592e4f9f9318.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/6861dde8-c473-4a54-a17a-592e4f9f9318.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQJFaLv32asjdkQ-GSqMua7xkOA0tAh4ntZfNk_yF2AeB5MpRpCCFaAu_S56RgiNxdh5ngeociHWKtpDDq1gQMNuJomNw)

This function returns the joining type of a character as defined in Table 8-2 Primary Arabic Joining Classes of the Unicode standard available at [http://www.unicode.org/versions/Unicode4.0.0/ch08.pdf#G7462](http://www.unicode.org/versions/Unicode4.0.0/ch08.pdf#G7462), using data provided in file ArabicShaping.txt and UnicodeData.txt of the Unicode Character Database available at [http://www.unicode.org/Public/UNIDATA/ArabicShaping.txt](http://www.unicode.org/Public/UNIDATA/ArabicShaping.txt) and [http://www.unicode.org/Public/UNIDATA/UnicodeData.txt](http://www.unicode.org/Public/UNIDATA/UnicodeData.txt).

There are a few macros defined in fribidi-joining-types.h for querying a joining type.

## Returns

Possible values for a **FriBidiJoiningType** are as follows:

: 
  **FRIBIDI_JOINING_TYPE_U**
  
  NUn-joining, e.g. Full Stop.
  
  **FRIBIDI_JOINING_TYPE_R**
  
  Right-joining, e.g. Arabic Letter Dal.
  
  **FRIBIDI_JOINING_TYPE_D**
  
  Dual-joining, e.g. Arabic Letter Ain.
  
  **FRIBIDI_JOINING_TYPE_C**
  
  Join-Causing, e.g. Tatweel, ZWJ.
  
  **FRIBIDI_JOINING_TYPE_T**
  
  Transparent, e.g. Arabic Fatha.
  
  **FRIBIDI_JOINING_TYPE_L**
  
  Left-joining, i.e. Fictional.
  
  **FRIBIDI_JOINING_TYPE_G**
  
  IGnored, e.g. LRE, RLE, ZWNBSP.

## See Also

**[fribidi_charset_to_unicode](https://linux.die.net/man/3/fribidi_charset_to_unicode)** (3), **[fribidi_unicode_to_charset](https://linux.die.net/man/3/fribidi_unicode_to_charset)** (3), **[fribidi_parse_charset](https://linux.die.net/man/3/fribidi_parse_charset)** (3), **fribidi_shape_arabic** (3), **[fribidi_get_par_direction](https://linux.die.net/man/3/fribidi_get_par_direction)** (3), **[fribidi_get_par_embedding_levels](https://linux.die.net/man/3/fribidi_get_par_embedding_levels)** (3), **[fribidi_reorder_line](https://linux.die.net/man/3/fribidi_reorder_line)** (3), **[fribidi_get_bidi_type](https://linux.die.net/man/3/fribidi_get_bidi_type)** (3), **[fribidi_get_bidi_types](https://linux.die.net/man/3/fribidi_get_bidi_types)** (3), **[fribidi_get_bidi_type_name](https://linux.die.net/man/3/fribidi_get_bidi_type_name)** (3), **[fribidi_debug_status](https://linux.die.net/man/3/fribidi_debug_status)** (3), **[fribidi_mirroring_status](https://linux.die.net/man/3/fribidi_mirroring_status)** (3), **[fribidi_set_mirroring](https://linux.die.net/man/3/fribidi_set_mirroring)** (3), **[fribidi_reorder_nsm_status](https://linux.die.net/man/3/fribidi_reorder_nsm_status)** (3), **[fribidi_set_reorder_nsm](https://linux.die.net/man/3/fribidi_set_reorder_nsm)** (3), **[fribidi_log2vis_get_embedding_levels](https://linux.die.net/man/3/fribidi_log2vis_get_embedding_levels)** (3), **[fribidi_get_type](https://linux.die.net/man/3/fribidi_get_type)** (3), **[fribidi_get_type_internal](https://linux.die.net/man/3/fribidi_get_type_internal)** (3), **[fribidi_remove_bidi_marks](https://linux.die.net/man/3/fribidi_remove_bidi_marks)** (3), **[fribidi_log2vis](https://linux.die.net/man/3/fribidi_log2vis)** (3), **[fribidi_join_arabic](https://linux.die.net/man/3/fribidi_join_arabic)** (3), **[fribidi_get_joining_types](https://linux.die.net/man/3/fribidi_get_joining_types)** (3), **[fribidi_get_joining_type_name](https://linux.die.net/man/3/fribidi_get_joining_type_name)** (3), **[fribidi_get_mirror_char](https://linux.die.net/man/3/fribidi_get_mirror_char)** (3), **[fribidi_shape_mirroring](https://linux.die.net/man/3/fribidi_shape_mirroring)** (3), **[fribidi_shape](https://linux.die.net/man/3/fribidi_shape)** (3)

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEO4CpNwwYGpoGl-1cDyGF4w&pixel=true) ![https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/2024-09-03/1725348962877-3088dcfb607b475d8545c52166d6e058-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/2024-09-03/1725348962877-3088dcfb607b475d8545c52166d6e058-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/c160090cb29c4497860f7509f76bee4f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/c160090cb29c4497860f7509f76bee4f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/682243a23226439882cae59598c5d049-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/682243a23226439882cae59598c5d049-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQ2hqIKGu9WnBE_8EMjWSA31GZOjSpqmC3q6QLXpDUwY0DBXeHPV09YGVRooSA0DhuJvO1Tgka4gxD-Xe9RSkCso5M_kg)