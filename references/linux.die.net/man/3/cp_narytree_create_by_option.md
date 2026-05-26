---
title: cp_narytree_create_by_option(3) - Linux man pagetemu
source: "https://linux.die.net/man/3/cp_narytree_create_by_option"
---

# cp_narytree_create_by_option(3) - Linux man page

## Name

cp_narytree_create, cp_narytree_create_by_option, cp_narytree_destroy, cp_narytree_destroy_custom - red-black tree constructor / desctructor functions

## Synopsis

#include <cprops/nary.h>

**cp_narytree *cp_narytree_create(cp_compare_fn** *cmp* **);  
cp_narytree ***

: **cp_narytree_create_by_option(int** *mode* **,**

**int** *order* **, cp_compare_fn** *compare_fn* **, cp_copy_fn** *copy_key* **, cp_destructor_fn** *free_key* **, cp_copy_fn** *copy_value* **, cp_destructor_fn** *free_value* **);**

**void cp_narytree_destroy(cp_narytree *** *tree* **);  
void cp_narytree_destroy_custom(cp_narytree *** *tree* **,**

**cp_destructor_fn** *dk* **, cp_destructor_fn** *dv* **);**

## Description

**cp_narytree_create** allocates and initializes an N-ary tree object of the given order with the given compare function. The compare function should follow this prototype:

```
int cmp(void *a, void *b);
```

and return 0 for matching keys, > 0 if a > b and < 0 if a < b (strcmp semantics). The created tree is not synchronized (COLLECTION_MODE_NOSYNC mode bit is set).

**cp_narytree_create_by_option** allows specifying an initial operation mode. Note that unless COLLECTION_MODE_NOSYNC is set on the *mode* parameter, tree operations are synchronized. The *copy_key* and *copy_value* functions are used on insertion if COLLECTION_MODE_COPY is set. If COLLECTION_MODE_COPY is set and either of these is NULL, inserted keys and / or values are inserted directly rather than copies.  
The *free_key* and *free_value* functions are used on item removal or tree destruction if COLLECTION_MODE_DEEP is set. If COLLECTION_MODE_DEEP is set and either of these is NULL, no cleanup is performed on keys and / or values. This makes it possible to apply the copy/ deep mechanism to keys or values only.

**cp_narytree_destroy** recursively deallocates the tree structure using the current mode settings. **cp_narytree_destroy_custom** sets the COLLECTION_MODE_DEEP mode bit and destroys the tree using the given key and value destructor functions. Specifying a NULL destructor function or functions precludes key deallocation, value deallocation or both.

## Return Value

**cp_narytree_create** and **cp_narytree_create_by_option** return a newly allocated cp_narytree object on success or NULL on failure.

## Referenced By

**[cp_narytree](https://linux.die.net/man/3/cp_narytree)** (3), **[cp_narytree_set_mode](https://linux.die.net/man/3/cp_narytree_set_mode)** (3) '9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEP-eLZi9YV4yHUSZOSJk_Vs&pixel=true) ![https://img.kwcdn.com/product/fancy/6861dde8-c473-4a54-a17a-592e4f9f9318.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/6861dde8-c473-4a54-a17a-592e4f9f9318.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/e4ddd49a8ba64f0cbe7648bc8fe04bfc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/e4ddd49a8ba64f0cbe7648bc8fe04bfc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/efcf5c35-4b37-4c96-82a6-8ee27b493a8e.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/efcf5c35-4b37-4c96-82a6-8ee27b493a8e.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/4f43cc9f36c54f1ea06be62091a28edb-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/4f43cc9f36c54f1ea06be62091a28edb-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQe3vnn72itkeAUuT_DZyeIIA15UMZaenHCBB153pXI2CDGubK7-TwcziZcFNnV2LlExxBsa9CTtvOq6A2DmGsT6e3Crw)