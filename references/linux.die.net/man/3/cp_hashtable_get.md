---
title: cp_hashtable_get(3) - Linux man pageTemu
source: "https://linux.die.net/man/3/cp_hashtable_get"
---

# cp_hashtable_get(3) - Linux man page

## Name

cp_hashtable_get, cp_hashtable_get_by_option - lookup a hashtable entry by key

## Synopsis

**#include <cprops/hashtable.h>**

**void *cp_hashtable_get(cp_hashtable *** *table* **, void *** *key* **);  
void *cp_hashtable_get_by_option(cp_hashtable *** *table* **, void *** *key* **,**

**int** *mode* **);**

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&Temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEOEqHwKFqD4ZoDP9mYnvU0c&pixel=true) ![https://img.kwcdn.com/product/open/35e1f56df51e4f84ae13d795f99fc90b-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/35e1f56df51e4f84ae13d795f99fc90b-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![](https://aimg.kwcdn.com/upload_aimg/material_res/706084cb-d18c-446d-af62-5712c360a051.png.slim.png)  ![](https://aimg.kwcdn.com/upload_aimg/material_res/b456e8e7-65d1-4a3e-92ec-a7206e59d00f.png.slim.png) ![https://img.kwcdn.com/product/open/4c1268c84b23425e959dbdff97d95f85-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/4c1268c84b23425e959dbdff97d95f85-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![](https://aimg.kwcdn.com/upload_aimg/material_res/706084cb-d18c-446d-af62-5712c360a051.png.slim.png)  ![](https://aimg.kwcdn.com/upload_aimg/material_res/b456e8e7-65d1-4a3e-92ec-a7206e59d00f.png.slim.png) ![https://img.kwcdn.com/product/fancy/3fb93b6d-4bfe-4314-b9ae-1fe545f69151.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/3fb93b6d-4bfe-4314-b9ae-1fe545f69151.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![](https://aimg.kwcdn.com/upload_aimg/material_res/706084cb-d18c-446d-af62-5712c360a051.png.slim.png) -32%  ![](https://aimg.kwcdn.com/upload_aimg/material_res/b456e8e7-65d1-4a3e-92ec-a7206e59d00f.png.slim.png) ![https://img.kwcdn.com/product/open/6525a4526a1340038b8962f6a657e369-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/6525a4526a1340038b8962f6a657e369-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![](https://aimg.kwcdn.com/upload_aimg/material_res/706084cb-d18c-446d-af62-5712c360a051.png.slim.png)  ![](https://aimg.kwcdn.com/upload_aimg/material_res/b456e8e7-65d1-4a3e-92ec-a7206e59d00f.png.slim.png)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSjRvWVzH0uNmDC0p_IzLUAB54PFQIxCPGwzRpHG1aBY5DuDv7kgG_68BUVoITP6UKdb3aqcxv8fGkfANjzRrvUEISOdQ)

**cp_hashtable_get** looks up the value stored under *key* . **cp_hashtable_get_by_option** allows specifying the retrieval *mode* as well. If **COLLECTION_MODE_MULTIPLE_VALUES** is set the hashtable is searched for multiple matches for *key* and the result, even if it is a single item, is returned in a newly created *cp_list* . The result list is created with the same mode, value copy function and value destructor as the hashtable. Hence the result list contains copies of values if **COLLECTION_MODE_COPY** was set on the table, and calling the list destructor triggers calls to the value finalization function if **COLLECTION_MODE_DEEP** is set. Also note that like **cp_list_iterator** and **cp_hashlist_iterator** the table and the result list share the same synchronization mechanism. These features add up to a consistent api behavior but also introduce certain subtleties. Potential complications are avoided by refraining from using the **COLLECTION_MODE_DEEP** bit with hashtables.

## Return Value

get functions return the value the *key* maps to, or if **COLLECTION_MODE_MULTIPLE_VALUES** is set, a pointer to a newly created *cp_list* containing all matches; or **NULL** on error or if there is no mapping for the specified key. NULL may also be returned if a locking error occurs.

## Errors

**EINVAL**

- the *table* or *key* parameter are NULL.

**ENOMEM**

- **COLLECTION_MODE_MULTIPLE_VALUES** is set and the result list creation failed.
**EDEADLK**
: - a locking error occured. This should not normally come up unless accessing the collection lock directly rather than using api calls.

## See Also

**[cp_hashtable](https://linux.die.net/man/3/cp_hashtable)** (3), **[cp_hashlist_get](https://linux.die.net/man/3/cp_hashlist_get)** (3), **[cp_list](https://linux.die.net/man/3/cp_list)** (3)

## Referenced By

**[cp_hashtable_contains](https://linux.die.net/man/3/cp_hashtable_contains)** (3), **[cp_hashtable_put](https://linux.die.net/man/3/cp_hashtable_put)** (3), **[cp_hashtable_set_mode](https://linux.die.net/man/3/cp_hashtable_set_mode)** (3)