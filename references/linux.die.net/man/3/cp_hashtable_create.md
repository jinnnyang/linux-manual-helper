---
title: cp_hashtable_create(3) - Linux man pagetemuTemu
source: "https://linux.die.net/man/3/cp_hashtable_create"
---

# cp_hashtable_create(3) - Linux man page

## Name

cp_hashtable_create, cp_hashtable_create_by_mode, cp_hashtable_create_copy_mode, cp_hashtable_create_by_option - hashtable constructor functions

## Synopsis

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEDenSWzt8M-dnnXQXjqQDhI&pixel=true) ![https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/3fb93b6d-4bfe-4314-b9ae-1fe545f69151.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/3fb93b6d-4bfe-4314-b9ae-1fe545f69151.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRg1p1Kg6NrtmlTQ4RqRApr4r9Ly-Kh73a2kd9qWwWjObvgJ8SFMdPaLvrCt_7ieb2gpCeUb6QWs7ebpF9ZtMWmkEoaww)

**#include <cprops/hashtable.h>**

**cp_hashtable *cp_hashtable_create(unsigned long** *size_hint* **,**

**cp_hashfunction** *hash_fn* **, cp_compare_fn** *compare_fn* **);  
cp_hashtable *cp_hashtable_create_by_mode(int** *mode* **,**

**unsigned long** *size_hint* **, cp_hashfunction** *hash_fn* **, cp_compare_fn** *compare_fn* **);  
cp_hashtable ***

: **cp_hashtable_create_copy_mode(unsigned long** *size_hint* **,**

**cp_hashfunction** *cp_hashfn* **, cp_compare_fn** *compare_fn* **, cp_copy_fn** *copy_key* **, cp_destructor_fn** *free_key* **); cp_copy_fn** *copy_value* **cp_destructor_fn** *free_value* **);  
cp_hashtable ***

: **cp_hashtable_create_by_option(int** *mode* **,**

**unsigned long** *size_hint* **, cp_hashfunction** *hash_fn* **, cp_compare_fn** *compare_fn* **, cp_copy_fn** *copy_key* **, cp_destructor_fn** *free_key* **); cp_copy_fn** *copy_value* **cp_destructor_fn** *free_value* **);**

## Description

**cp_hashtable_create** creates a hashtable using *size_hint* as an estimate for the required table size. Items are indexed using the specified *hash_fn* . The hash function should be defined as

: 
  ```
  unsigned long hash_fn(void *key);
  ```

and ideally return evenly distributed values in the lower bits for different *key* values. The hash function's return value for a particular key is known as the *hash code* for this key and this number taken modulo the internal table size determines the index for the given key. Since the hash function is not known in advance and the table size is kept on the order of the number of entries, this index is not necessarily unique. Therefore a comparison function defined as
: 
  ```
  int hash_compare(void *a, void *b);
  ```

is needed to identify the requested key upon retrieval if multiple keys map to the same index. The comparison function should return 0 for matching items, non-zero otherwise (''strcmp semantics''). A frequent error is to write the comparison function so that it returns 1 'for a successful match', leading to unexpected behavior - typically, on low fill factors, items 'disappear', on higher fill factors, false matches are returned.

Tables created with the default mode (0) synchronize all table operations (item insertion, retrieval and removal, table resizing and deleting) and perform no memory management - keys and values are neither copied nor deallocated. Different behavior can also be specified by calling **cp_hashtable_create_by_mode** and specifying a non-zero *mode* value, e.g. **COLLECTION_MODE_NOSYNC** where table access is done in a single thread or is synchronized externally. **cp_hashtable_create_copy_mode** creates a table with the **COLLECTION_MODE_COPY** and **COLLECTION_MODE_DEEP** bits set. If non-null *copy_key* and *copy_value* functions are specified, they are used to insert copies of the keys and values given in insertion functions respectively. Likewise, the *free_key* and *free_value* functions will, if not null, be called upon key and value respectively when removing an entry from the table. Both functions' prototypes should follow
: 
  ```
  void *copy_function(void *item);
  ```

**cp_hashtable_create_by_option** is simillar to **cp_hashtable_create_copy_mode** but allows specifying any *mode* . Note that copy functions will only be called if **COLLECTION_MODE_COPY** is set and finalization functions will only be called if **COLLECTION_MODE_DEEP** is set.

By default tables will resize on insertion when the number of entries in the table exceeds 70% of the internal table size, and on removal when the number of entries goes below 5% of the internal table size. Resizing is a potentially unpleasant affair, requiring the remapping of all entries in the table. A dedicated thread is kicked up to do this unless the mode bit **COLLECTION_MODE_NOSYNC** is set, in which case resizing is done synchronouosly. Resizing can be suppressed by setting **COLLECTION_MODE_NORESIZE** . Upper and lower fill factors may be set with **cp_hashtable_set_max_fill_factor** and **cp_hashtable_set_min_fill_factor** respectively. The table will not be resized below *min_size* which is set to *size_hint* on initialization and can be changed with **cp_hashtable_set_min_size** .

All mode bits can be set or reset after creation time by calling **cp_hashtable_set_mode** and **cp_hashtable_unset_mode** . Note that tables constructed with **COLLECTION_MODE_NOSYNC** set do not initialize the synchronization features, and subsequent attempts to perform thread safe operations may behave unpredictably. If a hashtable may be accessed by multiple threads at any point, it should not be initialized with **COLLECTION_MODE_NOSYNC** .

## Return Value

all constructor functions return a pointer to a newly allocated hashtable instance on success, or **NULL** on failure.

## Errors

**ENOMEM** an internal memory allocation failed.

## See Also

**[cp_hashtable](https://linux.die.net/man/3/cp_hashtable)** (3), **[cp_hashtable_set_mode](https://linux.die.net/man/3/cp_hashtable_set_mode)** (3), **[cp_hashtable_set_max_fill_factor](https://linux.die.net/man/3/cp_hashtable_set_max_fill_factor)** (3), **[cp_hashlist](https://linux.die.net/man/3/cp_hashlist)** (3)

## Referenced By

**[cp_hashlist_create](https://linux.die.net/man/3/cp_hashlist_create)** (3), **[cp_hashtable_destroy](https://linux.die.net/man/3/cp_hashtable_destroy)** (3), **[cp_hashtable_remove_deep](https://linux.die.net/man/3/cp_hashtable_remove_deep)** (3), **[cp_hashtable_set_min_size](https://linux.die.net/man/3/cp_hashtable_set_min_size)** (3) '9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&Temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEOEqHwKFqD4ZoDP9mYnvU0c&pixel=true) ![https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![](https://aimg.kwcdn.com/upload_aimg/material_res/706084cb-d18c-446d-af62-5712c360a051.png.slim.png)  ![](https://aimg.kwcdn.com/upload_aimg/material_res/b456e8e7-65d1-4a3e-92ec-a7206e59d00f.png.slim.png) ![https://img.kwcdn.com/product/open/2024-09-03/1725348962877-3088dcfb607b475d8545c52166d6e058-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/2024-09-03/1725348962877-3088dcfb607b475d8545c52166d6e058-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![](https://aimg.kwcdn.com/upload_aimg/material_res/706084cb-d18c-446d-af62-5712c360a051.png.slim.png)  ![](https://aimg.kwcdn.com/upload_aimg/material_res/b456e8e7-65d1-4a3e-92ec-a7206e59d00f.png.slim.png) ![https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![](https://aimg.kwcdn.com/upload_aimg/material_res/706084cb-d18c-446d-af62-5712c360a051.png.slim.png) -57%  ![](https://aimg.kwcdn.com/upload_aimg/material_res/b456e8e7-65d1-4a3e-92ec-a7206e59d00f.png.slim.png) ![https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/fb913d9b26fa571c527fce416c2e72fc.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/fb913d9b26fa571c527fce416c2e72fc.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![](https://aimg.kwcdn.com/upload_aimg/material_res/706084cb-d18c-446d-af62-5712c360a051.png.slim.png)  ![](https://aimg.kwcdn.com/upload_aimg/material_res/b456e8e7-65d1-4a3e-92ec-a7206e59d00f.png.slim.png)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQ_ahiylJ9woMD06GbQTeneFaHxJwnbO0FPooUDOE_Wmu6w4uKUrp-nEDLNdnKSbgKd0pm3DKKuazbA5Tnq_CkihNJfVw)