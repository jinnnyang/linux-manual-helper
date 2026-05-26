---
title: confdb_object_find_start(3) - Linux man pagetemu
source: "https://linux.die.net/man/3/confdb_object_find_start"
---

# confdb_object_find_start(3) - Linux man page

## Name

confdb_object_find - Find a named object in the Configuration Database

## Synopsis

**#include <corosync/confdb.h>**

**confdb_error_t confdb_object_find_start(confdb_handle_t** *handle* **, unsigned int** *parent_object_handle* **);**

**confdb_error_t confdb_object_find(confdb_handle_t** *handle* **, unsigned int** *parent_object_handle* **, void** **object_name* **, int** *object_name_len* **, unsigned int** **object_handle* **);**

**confdb_error_t confdb_object_find_destroy(confdb_handle_t** *handle* **, unsigned int** *parent_object_handle* **);**

## Description

The **confdb_object_find** function repeatedly returns objects that match a given name. You must call **confdb_object_find_start** first. This establishes a context for the parent object so that it knows where you are in the list. Then the next call to **confdb_object_find** will return the handle of the first object that matches the passed in name. Subsequent calls will return any remaining objects with the same name. The function returns CONFDB_ERR_ACCESS when the all of the matching objects have been seen. You need to provide the same object name and length for each call to **confdb_object_find,** If you change either of then, the results are undefined. The library holds a seperate context for each parent object, so you can call confdb_object_iter() on several parent objects at the same time and they will not interfere. Nor will they interfere with **confdb_object_iter** or **confdb_key_iter** calls on the same parent object. **When you have finished searching for objects, call the confdb_object_find_destroy** library call to free up memory associated with the search context.

## Return Value

This call returns the CONFDB_OK value if successful, otherwise an error is returned.

## Errors

The errors are undocumented.

## See Also

**[confdb_overview](https://linux.die.net/man/8/confdb_overview)** (8), **[confdb_initialize](https://linux.die.net/man/3/confdb_initialize)** (3), **[confdb_finalize](https://linux.die.net/man/3/confdb_finalize)** (3), **[confdb_dispatch](https://linux.die.net/man/3/confdb_dispatch)** (3), **[confdb_object_create](https://linux.die.net/man/3/confdb_object_create)** (3), **[confdb_object_destroy](https://linux.die.net/man/3/confdb_object_destroy)** (3), **[confdb_object_parent_get](https://linux.die.net/man/3/confdb_object_parent_get)** (3), **[confdb_key_create](https://linux.die.net/man/3/confdb_key_create)** (3), **[confdb_key_delete](https://linux.die.net/man/3/confdb_key_delete)** (3), **[confdb_key_get](https://linux.die.net/man/3/confdb_key_get)** (3), **[confdb_key_replace](https://linux.die.net/man/3/confdb_key_replace)** (3), **confdb_object_find_start** (3), **confdb_object_find** (3), **[confdb_object_iter_start](https://linux.die.net/man/3/confdb_object_iter_start)** (3), **[confdb_object_iter](https://linux.die.net/man/3/confdb_object_iter)** (3), **[confdb_key_iter_start](https://linux.die.net/man/3/confdb_key_iter_start)** (3), **[confdb_key_iter](https://linux.die.net/man/3/confdb_key_iter)** (3),

## Referenced By

**[confdb_context_get](https://linux.die.net/man/3/confdb_context_get)** (3), **[confdb_context_set](https://linux.die.net/man/3/confdb_context_set)** (3), **[confdb_fd_get](https://linux.die.net/man/3/confdb_fd_get)** (3) '9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEPxYXvzXndSFDwBG4X8qAl0&pixel=true) ![https://img.kwcdn.com/product/open/2024-03-25/1711335992085-a5bc0e77c0314067ae86d894fb71e50b-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/2024-03-25/1711335992085-a5bc0e77c0314067ae86d894fb71e50b-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/eee281798acc4c1fb6d70ffaadee2ecc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/eee281798acc4c1fb6d70ffaadee2ecc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/d1325853-6718-4d09-a2de-c0663987e7a8.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/d1325853-6718-4d09-a2de-c0663987e7a8.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/e4ddd49a8ba64f0cbe7648bc8fe04bfc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/e4ddd49a8ba64f0cbe7648bc8fe04bfc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaTebM-dnPwqbUo_NyZ0apcSVkFSl3GHoa5Ts3hgdokYTUNW71oDxPObrVYy6zA28FFTlH5vFdXuJcqimFyimdxTawCIiQ)