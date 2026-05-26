---
title: cp_heap_get_mode(3) - Linux man pagetemu
source: "https://linux.die.net/man/3/cp_heap_get_mode"
---

# cp_heap_get_mode(3) - Linux man page

## Name

cp_heap_get_mode, cp_heap_set_mode, cp_heap_unset_mode - retrieve or change heap mode settings

## Synopsis

#include <cprops/heap.h>

**int cp_heap_get_mode(cp_heap *** *heap* **);**  
**void cp_heap_set_mode(cp_heap *** *heap* **, int** *mode* **);**  
**void cp_heap_unset_mode(cp_heap *** *heap* **, int** *mode* **);**

## Description

The following mode bits affect heap function behavior:

**COLLECTION_MODE_COPY** - if the heap was initialized with a non-null copy function, this function is  
invoked by *cp_heap_push (3)* when inserting items in the heap.  
**COLLECTION_MODE_DEEP** - if the heap was initialized with a non-null item destructor function, this  
function is invoked by *cp_heap_pop (3)* when removing items and by *cp_heap_destroy (3)* when deallocating the heap.  
**COLLECTION_MODE_NOSYNC** - if set, heap operations do not perform locking.

cp_heap_set_mode may be used to set the specified *mode* bits.  
cp_heap_unset_mode may be used to unset the specified *mode* bits.

## Return Value

cp_heap_get_mode returns the current heap mode settings.

## See Also

***[cp_heap_create](https://linux.die.net/man/3/cp_heap_create)** (3)* , ***[cp_heap_push](https://linux.die.net/man/3/cp_heap_push)** (3)* , ***[cp_heap_lock](https://linux.die.net/man/3/cp_heap_lock)** (3)* '9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEKfSLlxmTHVLYYml-OmyHbc&pixel=true) ![https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/74f9a13e/ad5fcac9-28da-4673-8e52-8cb9ac499de9/3a9e167a67a3bd61ddeec03ff4fdf63a.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/74f9a13e/ad5fcac9-28da-4673-8e52-8cb9ac499de9/3a9e167a67a3bd61ddeec03ff4fdf63a.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQ-X18eeY0nidNJKRspmfKwKzfnJiGKQQ2rMfATRWlviPs8vYqGXoaVYUSei3xfUldSw-YRZp35zHn8iJXFbdfH-V2DEQ)