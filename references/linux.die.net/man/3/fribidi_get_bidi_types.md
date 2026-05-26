---
title: fribidi_get_bidi_types(3) - Linux man pagetemu
source: "https://linux.die.net/man/3/fribidi_get_bidi_types"
---

# fribidi_get_bidi_types(3) - Linux man page

## Name

fribidi_get_bidi_types - get bidi types for an string of characters

## Synopsis

**#include <fribidi.h>**

**void fribidi_get_bidi_types  
(**

**const FriBidiChar *str,**

**const FriBidiStrIndex len,**

**FriBidiCharType *btypes**

**);**

## Parameters

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEO4CpNwwYGpoGl-1cDyGF4w&pixel=true) ![https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/79ec15e2-4a41-43d1-9702-e4fd8ad52710.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/79ec15e2-4a41-43d1-9702-e4fd8ad52710.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)

**const FriBidiChar *str**

: Input string.

**const FriBidiStrIndex len**
: Input string length.

**FriBidiCharType *btypes**
: 
  Output bidi types.
  
  Possible values for a **FriBidiCharType** are as follows:
: 
  **FRIBIDI_TYPE_LTR**
  
  Left-To-Right letter.
  
  **FRIBIDI_TYPE_RTL**
  
  Right-To-Left letter.
  
  **FRIBIDI_TYPE_AL**
  
  Arabic Letter.
  
  **FRIBIDI_TYPE_EN**
  
  European Numeral.
  
  **FRIBIDI_TYPE_AN**
  
  Arabic Numeral.
  
  **FRIBIDI_TYPE_ES**
  
  European number Separator.
  
  **FRIBIDI_TYPE_ET**
  
  European number Terminator.
  
  **FRIBIDI_TYPE_CS**
  
  Common Separator.
  
  **FRIBIDI_TYPE_NSM**
  
  Non Spacing Mark.
  
  **FRIBIDI_TYPE_BN**
  
  Boundary Neutral.
  
  **FRIBIDI_TYPE_BS**
  
  Block Separator.
  
  **FRIBIDI_TYPE_SS**
  
  Segment Separator.
  
  **FRIBIDI_TYPE_WS**
  
  WhiteSpace.
  
  **FRIBIDI_TYPE_ON**
  
  Other Neutral.
  
  **FRIBIDI_TYPE_LRE**
  
  Left-to-Right Embedding.
  
  **FRIBIDI_TYPE_RLE**
  
  Right-to-Left Embedding.
  
  **FRIBIDI_TYPE_LRO**
  
  Left-to-Right Override.
  
  **FRIBIDI_TYPE_RLO**
  
  Right-to-Left Override.
  
  **FRIBIDI_TYPE_PDF**
  
  Pop Directional Flag.

## Description

This function finds the bidi types of an string of characters. See fribidi_get_bidi_type() for more information about the bidi types returned by this function.

## See Also

**[fribidi_charset_to_unicode](https://linux.die.net/man/3/fribidi_charset_to_unicode)** (3), **[fribidi_unicode_to_charset](https://linux.die.net/man/3/fribidi_unicode_to_charset)** (3), **[fribidi_parse_charset](https://linux.die.net/man/3/fribidi_parse_charset)** (3), **fribidi_shape_arabic** (3), **[fribidi_get_par_direction](https://linux.die.net/man/3/fribidi_get_par_direction)** (3), **[fribidi_get_par_embedding_levels](https://linux.die.net/man/3/fribidi_get_par_embedding_levels)** (3), **[fribidi_reorder_line](https://linux.die.net/man/3/fribidi_reorder_line)** (3), **[fribidi_get_bidi_type](https://linux.die.net/man/3/fribidi_get_bidi_type)** (3), **[fribidi_get_bidi_type_name](https://linux.die.net/man/3/fribidi_get_bidi_type_name)** (3), **[fribidi_debug_status](https://linux.die.net/man/3/fribidi_debug_status)** (3), **[fribidi_mirroring_status](https://linux.die.net/man/3/fribidi_mirroring_status)** (3), **[fribidi_set_mirroring](https://linux.die.net/man/3/fribidi_set_mirroring)** (3), **[fribidi_reorder_nsm_status](https://linux.die.net/man/3/fribidi_reorder_nsm_status)** (3), **[fribidi_set_reorder_nsm](https://linux.die.net/man/3/fribidi_set_reorder_nsm)** (3), **[fribidi_log2vis_get_embedding_levels](https://linux.die.net/man/3/fribidi_log2vis_get_embedding_levels)** (3), **[fribidi_get_type](https://linux.die.net/man/3/fribidi_get_type)** (3), **[fribidi_get_type_internal](https://linux.die.net/man/3/fribidi_get_type_internal)** (3), **[fribidi_remove_bidi_marks](https://linux.die.net/man/3/fribidi_remove_bidi_marks)** (3), **[fribidi_log2vis](https://linux.die.net/man/3/fribidi_log2vis)** (3), **[fribidi_join_arabic](https://linux.die.net/man/3/fribidi_join_arabic)** (3), **[fribidi_get_joining_type](https://linux.die.net/man/3/fribidi_get_joining_type)** (3), **[fribidi_get_joining_types](https://linux.die.net/man/3/fribidi_get_joining_types)** (3), **[fribidi_get_joining_type_name](https://linux.die.net/man/3/fribidi_get_joining_type_name)** (3), **[fribidi_get_mirror_char](https://linux.die.net/man/3/fribidi_get_mirror_char)** (3), **[fribidi_shape_mirroring](https://linux.die.net/man/3/fribidi_shape_mirroring)** (3), **[fribidi_shape](https://linux.die.net/man/3/fribidi_shape)** (3)