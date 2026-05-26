---
title: cp_rbtree_callback_postorder(3) - Linux man pagetemu
source: "https://linux.die.net/man/3/cp_rbtree_callback_postorder"
---

# cp_rbtree_callback_postorder(3) - Linux man page

## Name

cp_rbtree_insert, cp_rbtree_get, cp_rbtree_delete, cp_rbtree_contains, cp_rbtree_callback, cp_rbtree_callback_preorder, cp_rbtree_callback_postorder, cp_rbtree_count - red-black tree operations

## Synopsis

#include <cprops/rb.h>  
#include <cprops/vector.h>

**void *cp_rbtree_insert(cp_rbtree *** *tree* **, void *** *key* **, void *** *value* **);  
void *cp_rbtree_get(cp_rbtree *** *tree* **, void *** *key* **);  
void *cp_rbtree_delete(cp_rbtree *** *tree* **, void *** *key* **);  
int cp_rbtree_contains(cp_rbtree *** *tree* **, void *** *key* **);  
int cp_rbtree_callback_preorder(cp_rbtree *** *tree* **,**

**cp_callback_fn** *callback* **, void *** *key* **);  
int cp_rbtree_callback(cp_rbtree *** *tree* **,**

**cp_callback_fn** *callback* **, void *** *key* **);  
int cp_rbtree_callback_postorder(cp_rbtree *** *tree* **,**

**cp_callback_fn** *callback* **, void *** *key* **);  
long cp_rbtree_count(cp_rbtree *** *tree* **);**

## Description

**cp_rbtree_insert** adds a mapping for the given *key* to the given *value* . If a mapping for the given key already exists and COLLECTION_MODE_MULTIPLE_VALUES is not set, the current mapping is replaced, and, if COLLECTION_MODE_DEEP is set, the old mapping key and value are destroyed. If COLLECTION_MODE_MULTIPLE_VALUES is set, the new value is added to the existing values mapped to the given key. By default COLLECTION_MODE_MULTIPLE_VALUES is not set.  
If COLLECTION_MODE_COPY is set, the given *key* and *value* parameters are copied before being inserted. Unless COLLECTION_MODE_NOSYNC is set, the insert function will write-lock the tree before performing the insertion.

**cp_rbtree_get** returns the current mapping for the requested *key* or NULL if none exists. Unless COLLECTION_MODE_NOSYNC is set, the tree is read-locked. If COLLECTION_MODE_MULTIPLE_VALUES is set, the returned value is a **[cp_vector](https://linux.die.net/man/3/cp_vector)** (3) object containing all values for the given key.

**cp_rbtree_delete** removes the current mapping for the given *key* and returns the *value* associated to it or NULL if there was no mapping for the given key. The return value is usable to indicate that a deletion has taken place. Note that the returned pointer may be invalid if COLLECTION_MODE_DEEP is set and the tree has a non-null value destructor function set. Unless COLLECTION_MODE_NOSYNC is set, the deletion function write-locks the tree.

**cp_rbtree_contains** returns non-zero if the tree contains a mapping for the given *key* or zero if not.

**cp_rbtree_callback** performs an in-order scan of the tree, invoking the given callback function with each mapping and the given parameter. **cp_rbtree_callback_preorder** performs a pre-order scan of the tree, and **cp_rbtree_callback_postorder** performs a post-order scan of the tree. The callback iteration is terminated if the callback function returns non-zero. The prototype for the callback function is as follows:

```
int callback_fn(void *entry, void *client_prm);
```

The callback function is invoked iteratively with *entry* pointing to the current tree node. Here is an example callback function implementation, which prints the key and value addresses for each mapping:

```
int callback(void *entry, void *prm)
{
```

cp_rbnode *node = entry;

printf("key %p, value %p0, node->key, node->value);

return 0;

}

**cp_rbtree_count** returns the number of mappings currently stored in a tree.

## Return Value

**cp_rbtree_insert** and **cp_rbtree_delete** return the affected value on success or NULL on failure. **cp_rbtree_get** returns the value mapped to the requested key or NULL on failure or if no such mapping exists.

Note that these functions may fail if locking fails. This means that for a synchronized table (ie COLLECTION_MODE_NOSYNC not set), cp_rbtree_get could return NULL although a mapping actually exists. Applications should check errno to determine whether no mapping was found (errno not set) or locking has failed (errno will be set to EBUSY, EINVAL or EDEADLK).

**cp_rbtree_contains** returns non-zero if the tree contains a mapping for the requested key or zero if no mapping was found or on locking errors - see above.

**cp_rbtree_callback** returns 0 if the iteration completes successfully, -1 on locking error, or the non-zero value returned by the callback function causing the iteration to abort.

**cp_rbtree_count** returns the number of mappings currently stored.

## See Also

**[cp_rbtree_lock](https://linux.die.net/man/3/cp_rbtree_lock)** (3), **[cp_rbtree_set_mode](https://linux.die.net/man/3/cp_rbtree_set_mode)** (3), **[cp_vector](https://linux.die.net/man/3/cp_vector)** (3) **[errno](https://linux.die.net/man/3/errno)** (3)

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEKvsFzKnRkgCnOYbjhwhjqk&pixel=true) ![https://img.kwcdn.com/product/fancy/875a47d7-7ac5-4aad-89d6-c6bc3af112d9.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/875a47d7-7ac5-4aad-89d6-c6bc3af112d9.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/74f9a13e/ad5fcac9-28da-4673-8e52-8cb9ac499de9/3a9e167a67a3bd61ddeec03ff4fdf63a.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/74f9a13e/ad5fcac9-28da-4673-8e52-8cb9ac499de9/3a9e167a67a3bd61ddeec03ff4fdf63a.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/local-image/s118/21a4885b68/46b114e3-814f-4558-ba66-ab1310a55135_1024x1024.png?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/local-image/s118/21a4885b68/46b114e3-814f-4558-ba66-ab1310a55135_1024x1024.png?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/469a315ffbe74599974f3c4bef31e538-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/469a315ffbe74599974f3c4bef31e538-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)