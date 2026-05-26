---
title: "cp_avltree_delete(3): AVL tree operations - Linux man pagetemutemu"
source: "https://linux.die.net/man/3/cp_avltree_delete"
---

# cp_avltree_delete(3) - Linux man page

## Name

cp_avltree_insert, cp_avltree_get, cp_avltree_delete, cp_avltree_contains, cp_avltree_callback, cp_avltree_count - AVL tree operations

## Synopsis

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEI3QRXJuRLO9n9H4fU8iRW8&pixel=true) ![https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/79ec15e2-4a41-43d1-9702-e4fd8ad52710.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/79ec15e2-4a41-43d1-9702-e4fd8ad52710.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/1ef5daf9fe37709c9497564be12a140d.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/1ef5daf9fe37709c9497564be12a140d.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/b3307394-d7de-4ccd-bbbf-fe630fe0576e.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/b3307394-d7de-4ccd-bbbf-fe630fe0576e.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) #include <cprops/avl.h>  
#include <cprops/vector.h>

**void *cp_avltree_insert(cp_avltree *** *tree* **, void *** *key* **, void *** *value* **);**  
**void *cp_avltree_get(cp_avltree *** *tree* **, void *** *key* **);**  
**void *cp_avltree_delete(cp_avltree *** *tree* **, void *** *key* **);**  
**int cp_avltree_contains(cp_avltree *** *tree* **, void *** *key* **);**  
**int cp_avltree_callback(cp_avltree *** *tree* **, void *** *key* **);**  
**long cp_avltree_count(cp_avltree *** *tree* **);**

## Description

**cp_avltree_insert** adds a mapping for the given *key* to the given *value* . If a mapping for the given key already exists and COLLECTION_MODE_MULTIPLE_VALUES is not set, the current mapping is replaced, and, if COLLECTION_MODE_DEEP is set, the old mapping key and value are destroyed. If COLLECTION_MODE_MULTIPLE_VALUES is set, the new value is added to the existing values mapped to the given key. By default COLLECTION_MODE_MULTIPLE_VALUES is not set.  
If COLLECTION_MODE_COPY is set, the given *key* and *value* parameters are copied before being inserted. Unless COLLECTION_MODE_NOSYNC is set, the insert function will write-lock the tree before performing the insertion.

**cp_avltree_get** returns the current mapping for the requested *key* or NULL if none exists. Unless COLLECTION_MODE_NOSYNC is set, the tree is read-locked. If COLLECTION_MODE_MULTIPLE_VALUES is set, the returned value is a ***[cp_vector](https://linux.die.net/man/3/cp_vector)** (3)* object containing all values for the given key.

**cp_avltree_delete** removes the current mapping for the given *key* and returns the *value* associated to it or NULL if there was no mapping for the given key. The return value is usable to indicate that a deletion has taken place. Note that the returned pointer may be invalid if COLLECTION_MODE_DEEP is set and the tree has a non-null value destructor function set. Unless COLLECTION_MODE_NOSYNC is set, the deletion function write-locks the tree.

**cp_avltree_contains** returns non-zero if the tree contains a mapping for the given *key* or zero if not.

**cp_avltree_callback** performs an in-order scan of the tree, invoking the given callback function with each mapping and the given parameter. The callback iteration is terminated if the callback function returns non-zero. The prototype for the callback function is as follows:

```
int callback_fn(void *entry, void *client_prm);
```

The callback function is invoked iteratively with *entry* pointing at the current tree node. Here is an example callback function implementation, which prints the key and value addresses for each mapping:

```
int callback(void *entry, void *prm)
{
    cp_avlnode *node = entry;
    printf("key %p, value %p0, node->key, node->value);
    return 0;
}
```

**cp_avltree_count** returns the number of mappings currently stored in a tree.

## Return Value

**cp_avltree_insert** and **cp_avltree_delete** return the affected value on success or NULL on failure. **cp_avltree_get** returns the value mapped to the requested key or NULL on failure or if no such mapping exists.

Note that these functions may fail if locking fails. This means that for a synchronized table (ie COLLECTION_MODE_NOSYNC not set), cp_avltree_get could return NULL although a mapping actually exists. Applications should check errno to determine whether no mapping was found (errno not set) or locking has failed (errno will be set to EBUSY, EINVAL or EDEADLK).

**cp_avltree_contains** returns non-zero if the tree contains a mapping for the requested key or zero if no mapping was found or on locking errors - see above.

**cp_avltree_callback** returns 0 if the iteration completes successfully, -1 on locking error, or the non-zero value returned by the callback function causing the iteration to abort.

**cp_avltree_count** returns the number of mappings currently stored.

## See Also

***[cp_avltree_lock](https://linux.die.net/man/3/cp_avltree_lock)** (3)* , ***[cp_avltree_set_mode](https://linux.die.net/man/3/cp_avltree_set_mode)** (3)* , ***[cp_vector](https://linux.die.net/man/3/cp_vector)** (3) **[errno](https://linux.die.net/man/3/errno)** (3)*

## Referenced By

**[cp_avltree](https://linux.die.net/man/3/cp_avltree)** (3) '9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEI3QRXJuRLO9n9H4fU8iRW8&pixel=true) ![https://img.kwcdn.com/product/fancy/875a47d7-7ac5-4aad-89d6-c6bc3af112d9.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/875a47d7-7ac5-4aad-89d6-c6bc3af112d9.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/local-image/s118/21a4885b68/46b114e3-814f-4558-ba66-ab1310a55135_1024x1024.png?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/local-image/s118/21a4885b68/46b114e3-814f-4558-ba66-ab1310a55135_1024x1024.png?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/ca66420c-10ac-4a1b-9817-b621a9af084b.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/ca66420c-10ac-4a1b-9817-b621a9af084b.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaT8_2thifD9oFMsMkvDbMDsXbslxyoSxL3xFWkW57Q8zTJHy7O-N6kXJ55YS2HaO_5nsakes6YALQ-dYK7yfff2Vk3sEw)