---
title: "cp_heap_destroy(3): create/destroy heap - Linux man pagetemu"
source: "https://linux.die.net/man/3/cp_heap_destroy"
---

# cp_heap_destroy(3) - Linux man page

## Name

cp_heap_create, cp_heap_create_by_option cp_heap_destroy - create / destroy a heap

## Synopsis

#include <cprops/heap.h>

**cp_heap *cp_heap_create(cp_compare_fn** *cmp* **);  
cp_heap ***

: **cp_heap_create_by_option(int** *mode* **,**

**int** *size_hint* **, cp_compare_fn** *compare_fn* **, cp_copy** *copy* **, cp_destructor_fn** *dtr* **);**

**void cp_heap_destroy(cp_heap *** *heap* **);**

## Description

cp_heap_create creates an empty synchronized heap using the given compare function. The compare function should implement ''strcmp semantics'' and conform to the following prototype:

: 
  ```
  int comp(void *a, void *b);
  ```

The return value should be  
> 0 if A > B  
= 0 if A == B  
< 0 if A < B  
where A and B are the items pointed at by pointers a and b respectively. The functions cp_hash_compare_* defined in <cprops/hashtable.h> may be used for cp_heap as well.

cp_heap_create_by_option allow specifying an initial mode, a size hint and item copy and destructor functions. The constructed heap is initialized with sufficient storage to accomodate at least *size_hint* items. If the heap mode has the COLLECTION_MODE_NOSYNC bit set, heap operations do not perform locking. If the COLLECTION_MODE_COPY bit is set, subsequent cp_heap_push (3) calls will insert the copy obtained using the *copy* function to the heap. If the COLLETION_MODE_DEEP bit is set, cp_heap_pop (3) and cp_heap_destroy (3) invoke the *dtr* function on the items being removed from the heap.

cp_heap_destroy releases the memory associated with the given *heap* .

## Return Value

cp_heap_create and cp_heap_create_by_option return a newly allocated heap structure on success or NULL on failure.

## See Also

**[cp_hashtable](https://linux.die.net/man/3/cp_hashtable)** (3), **[cp_heap_push](https://linux.die.net/man/3/cp_heap_push)** (3), **[cp_heap_pop](https://linux.die.net/man/3/cp_heap_pop)** (3)

## Referenced By

**[cp_heap](https://linux.die.net/man/3/cp_heap)** (3) '9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEKfSLlxmTHVLYYml-OmyHbc&pixel=true) ![https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/2024-09-03/1725348962877-3088dcfb607b475d8545c52166d6e058-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/2024-09-03/1725348962877-3088dcfb607b475d8545c52166d6e058-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/fb913d9b26fa571c527fce416c2e72fc.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/fb913d9b26fa571c527fce416c2e72fc.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaS2WrXNw8wD-0_e9us_gOx5gwwXrlX_K5Icq4W3caPOlIHMzJudVpeZ9v2YKkDSOZ1Z8Lr16WzoeMYsoPagWB2_7fWTAA)