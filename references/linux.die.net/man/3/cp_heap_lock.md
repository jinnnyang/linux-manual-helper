---
title: cp_heap_lock(3) - Linux man pagetemu
source: "https://linux.die.net/man/3/cp_heap_lock"
---

# cp_heap_lock(3) - Linux man page

## Name

cp_heap_lock, cp_heap_unlock - lock / unlock a heap for transaction like access

## Synopsis

#include <cprops/heap.h>

**int cp_heap_lock(cp_heap *** *heap* **, int** *type* **);**  
**int cp_heap_unlock(cp_heap *** *heap* **);**

## Description

Unless the mode bit COLLECTION_MODE_NOSYNC is set, heap operation are synchronized, i.e. prevent simultaneous access from multiple threads. cp_heap_lock is needed to perform a transaction-like operation consisting multiple heap operations that must complete before other threads are allowed access. cp_heap_lock locks the heap so that only the current thread can perform heap operations, and cp_heap_unlock releases the lock.

## Return Value

cp_heap_lock and cp_heap_unlock return 0 on success or non-zero on failure.

## See Also

## Referenced By

**[cp_heap](https://linux.die.net/man/3/cp_heap)** (3), **[cp_heap_unset_mode](https://linux.die.net/man/3/cp_heap_unset_mode)** (3) '9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEKfSLlxmTHVLYYml-OmyHbc&pixel=true) ![https://img.kwcdn.com/product/fancy/6861dde8-c473-4a54-a17a-592e4f9f9318.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/6861dde8-c473-4a54-a17a-592e4f9f9318.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/3fb93b6d-4bfe-4314-b9ae-1fe545f69151.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/3fb93b6d-4bfe-4314-b9ae-1fe545f69151.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/d8b097fd-c24e-49ab-aad4-63a6ed71bee8.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/d8b097fd-c24e-49ab-aad4-63a6ed71bee8.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRdmtPk9pCxGEOpM8t-bpVaZQabRNH8JGIQmCX7Z2zfMpw6PtCzKuHP8DTPAuYKfyzN18y_ea72qXxQcKItARpa5G8X_g)