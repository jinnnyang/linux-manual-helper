---
title: "cp_heap_pop(3): push/pop item on/from heap - Linux man pagetemu"
source: "https://linux.die.net/man/3/cp_heap_pop"
---

# cp_heap_pop(3) - Linux man page

## Name

cp_heap_push, cp_heap_pop - push / pop an item on / from a heap

## Synopsis

#include <cprops/heap.h>

**void *cp_heap_push(cp_heap *** *heap* **, void *** *item* **);**  
**void *cp_heap_pop(cp_heap *** *heap* **);**

## Description

cp_heap_push inserts the given *item* to the *heap* . If COLLECTION_MODE_COPY is set and the heap was initialized with a non-null copy function, the copy of the item obtained by invoking the copy function is inserted rather than the item itself.

cp_heap_pop returns the minimum item from the heap as determined using the heap compare function set at initialization. If the COLLECTION_MODE_DEEP mode bit is set and the heap was initialized with a non-null item destructor function, the destructor function in called on the item being removed.

## Return Value

cp_heap_push returns the affected item on success or NULL on allocation failure.

cp_heap_pop returns the minimum item or NULL if the heap is empty.

## See Also

***[cp_heap_create](https://linux.die.net/man/3/cp_heap_create)** (3)* , ***[cp_heap_set_mode](https://linux.die.net/man/3/cp_heap_set_mode)** (3)*

## Referenced By

**[cp_heap](https://linux.die.net/man/3/cp_heap)** (3), **[cp_heap_destroy](https://linux.die.net/man/3/cp_heap_destroy)** (3) '9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEKfSLlxmTHVLYYml-OmyHbc&pixel=true) ![https://img.kwcdn.com/product/open/35e1f56df51e4f84ae13d795f99fc90b-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/35e1f56df51e4f84ae13d795f99fc90b-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/e4ddd49a8ba64f0cbe7648bc8fe04bfc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/e4ddd49a8ba64f0cbe7648bc8fe04bfc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/0feffb95a4384c599a1484f753eaf00f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/0feffb95a4384c599a1484f753eaf00f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/efcf5c35-4b37-4c96-82a6-8ee27b493a8e.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/efcf5c35-4b37-4c96-82a6-8ee27b493a8e.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQrFaZWsRqbN-XJC76e62qmy1um5L2wDgzDtnlHYXJ9hXQwc9sof1Q9Qp49YL6EAbY4zyy2kmcAGdKW_DHd9aAmowTKag)