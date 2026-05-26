---
title: "cp_narytree_count(3): N-ary tree operations - Linux man pagetemutemu"
source: "https://linux.die.net/man/3/cp_narytree_count"
---

# cp_narytree_count(3) - Linux man page

## Name

cp_narytree_insert, cp_narytree_get, cp_narytree_delete, cp_narytree_contains, cp_narytree_callback, cp_narytree_count - N-ary tree operations

## Synopsis

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEP-eLZi9YV4yHUSZOSJk_Vs&pixel=true) ![https://img.kwcdn.com/product/open/35e1f56df51e4f84ae13d795f99fc90b-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/35e1f56df51e4f84ae13d795f99fc90b-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/4c1268c84b23425e959dbdff97d95f85-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/4c1268c84b23425e959dbdff97d95f85-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/3fb93b6d-4bfe-4314-b9ae-1fe545f69151.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/3fb93b6d-4bfe-4314-b9ae-1fe545f69151.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/6525a4526a1340038b8962f6a657e369-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/6525a4526a1340038b8962f6a657e369-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSsPgV5gB1YRMbktfn4z9KY5Nhe0DMq-xKwMoKQ7ppTkqnyFkNPdiqenCz64Lxf33_X3ST1DaATu75VkVeAhl0QIejk0g)

#include <cprops/nary.h>  
#include <cprops/vector.h>

**void *cp_narytree_insert(cp_narytree *** *tree* **, void *** *key* **, void *** *value* **);  
void *cp_narytree_get(cp_narytree *** *tree* **, void *** *key* **);  
void *cp_narytree_delete(cp_narytree *** *tree* **, void *** *key* **);  
int cp_narytree_contains(cp_narytree *** *tree* **, void *** *key* **);  
int cp_narytree_callback(cp_narytree *** *tree* **,**

**cp_callback_fn** *callback* **, void *** *prm* **)  
long cp_narytree_count(cp_narytree *** *tree* **);**

## Description

**cp_narytree_insert** adds a mapping for the given *key* to the given *value* . If a mapping for the given key already exists and COLLECTION_MODE_MULTIPLE_VALUES is not set, the current mapping is replaced, and, if COLLECTION_MODE_DEEP is set, the old mapping key and value are destroyed. If COLLECTION_MODE_MULTIPLE_VALUES is set, the new value is added to the existing values mapped to the given key. By default COLLECTION_MODE_MULTIPLE_VALUES is not set.  
If COLLECTION_MODE_COPY is set, the given *key* and *value* parameters are copied before being inserted. Unless COLLECTION_MODE_NOSYNC is set, the insert function will write-lock the tree before performing the insertion.

**cp_narytree_get** returns the current mapping for the requested *key* or NULL if none exists. Unless COLLECTION_MODE_NOSYNC is set, the tree is read-locked. If COLLECTION_MODE_MULTIPLE_VALUES is set, the returned value is a **[cp_vector](https://linux.die.net/man/3/cp_vector)** (3) object containing all values for the given key.

**cp_narytree_delete** removes the current mapping for the given *key* and returns the *value* associated to it or NULL if there was no mapping for the given key. The return value is usable to indicate that a deletion has taken place. Note that the returned pointer may be invalid if COLLECTION_MODE_DEEP is set and the tree has a non-null value destructor function set. Unless COLLECTION_MODE_NOSYNC is set, the deletion function write-locks the tree.

**cp_narytree_contains** returns non-zero if the tree contains a mapping for the given *key* or zero if not.

**cp_narytree_callback** performs an in-order scan of the table by mapping comparison order, invoking thegiven callback function with each mapping and the given parameter. The callback iteration is terminated if the callback function returns non-zero. The prototype for the callback function is as follows:

```
int callback_fn(void *entry, void *client_prm);
```

The callback function is invoked iteratively with *entry* pointing to the current table node. Here is an example callback function implementation, which prints the key and value addresses for each mapping:

```
int callback(void *entry, void *prm)
{
    cp_mapping *mapping = entry;
```

printf("key %p, value %p0, mapping->key, mapping->value);

return 0;

}

**cp_narytree_count** returns the number of mappings currently stored in a tree.

## Return Value

**cp_narytree_insert** and **cp_narytree_delete** return the affected value on success or NULL on failure. **cp_narytree_get** returns the value mapped to the requested key or NULL on failure or if no such mapping exists.

Note that these functions may fail if locking fails. This means that for a synchronized table (ie COLLECTION_MODE_NOSYNC not set), cp_narytree_get could return NULL although a mapping actually exists. Applications should check errno to determine whether no mapping was found (errno not set) or locking has failed (errno will be set to EBUSY, EINVAL or EDEADLK).

**cp_narytree_contains** returns non-zero if the tree contains a mapping for the requested key or zero if no mapping was found or on locking errors - see above.

**cp_narytree_callback** returns 0 if the iteration completes successfully, -1 on locking errors, or the non-zero value returned by the callback function causing the iteration to abort.

**cp_narytree_count** returns the number of mappings currently stored.

## See Also

**[cp_narytree_lock](https://linux.die.net/man/3/cp_narytree_lock)** (3), **[cp_narytree_set_mode](https://linux.die.net/man/3/cp_narytree_set_mode)** (3), **[cp_vector](https://linux.die.net/man/3/cp_vector)** (3) **[errno](https://linux.die.net/man/3/errno)** (3)

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEP-eLZi9YV4yHUSZOSJk_Vs&pixel=true) ![https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/2024-09-03/1725348962877-3088dcfb607b475d8545c52166d6e058-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/2024-09-03/1725348962877-3088dcfb607b475d8545c52166d6e058-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/fb913d9b26fa571c527fce416c2e72fc.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/fb913d9b26fa571c527fce416c2e72fc.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRqBfW2edLfTVvjeF0EE0u5Kd07uZ6D8lNl6AUJLc2bOCi6pWkaBX8b9uMGavW6qtDC5GUfTnMa453WFHaCXsoOOlTYug)