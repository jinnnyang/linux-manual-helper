---
title: cp_sorted_hash(3) - Linux man pagetemutemu
source: "https://linux.die.net/man/3/cp_sorted_hash"
---

# cp_sorted_hash(3) - Linux man page

## Name

cp_sorted_hash - an ordered hash table implementation

## Description

cp_sorted_hash is an ordered hash table implementation. Simillarly to cp_hashlist, an iteration order is conserved, but whereas in cp_hashlist the insertion order is maintained, here the ordering is determined by a user defined comparison function. Internally a hash table is used to store mappings by key, and these mappings are held in a red-black tree structure. In effect items are indexed by one key for the hash table lookup, and by another key for the ordered access.

This requires two compare functions - one for hash table operations, as described under cp_hashtable (3), and another for ordering. The ordering function function should match the following prototype:

: 
  ```
  int compare_function(cp_mapping *n, cp_mapping *m);
  ```

cp_mapping is a wrapper defined as
: 
  ```
  typedef struct _cp_mapping
  {
  ```
: 
  void *key;
  
  void *value;
: } cp_mapping;

The macros

**void *cp_mapping_key(cp_mapping *** *mapping* **);  
void *cp_mapping_value(cp_mapping *** *mapping* **);**

may be used to access mapped keys and values.

As a special case, when instantiated with a NULL mapping comparison function, the ordering comparison is determined using the hash comparison function.

## Interface

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESECa7Qo8l4cI2h0pmnh3jkNs&pixel=true) ![https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fmket/24d61dfbfb7c4d6030451d0027349eb4.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fmket/24d61dfbfb7c4d6030451d0027349eb4.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/35e1f56df51e4f84ae13d795f99fc90b-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/35e1f56df51e4f84ae13d795f99fc90b-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/61c5d3d98b674b10855179abf6ae0b97-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/61c5d3d98b674b10855179abf6ae0b97-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRFDu868X0m92jbga5hsTmyV5iqrgSo9RlxyKTMoDhbqBq0F90AVUjA-EjXcqcLN32HU8KEQi_jTD9kcdwyucG0k0gDHQ)

the following is a summary of functions provided by *<cprops/sorted_hash.h>* .

**cp_sorted_hash *cp_sorted_hash_create(cp_hashfunction** *hash* **,**

**cp_compare_fn** *cmp_key* **, cp_mapping_cmp_fn** *cmp_mapping* **);  
cp_sorted_hash ***

: **cp_sorted_hash_create_by_option(int** *mode* **,**

**unsigned long** *size_hint* **, cp_hashfunction** *hash* **, cp_compare_fn cmp_key, cp_mapping_cmp_fn** *cmp_mapping* **, cp_copy_fn** *key_copy* **, cp_destructor_fn** *key_dtr* **, cp_copy_fn** *val_copy* **, cp_destructor_fn** *val_dtr* **);**

**void cp_sorted_hash_destroy(cp_sorted_hash *** *table* **);  
void cp_sorted_hash_destroy_custom(cp_sorted_hash *** *table* **,**

**cp_destructor_fn** *key_dtr* **, cp_destructor_fn** *val_dtr* **);**

**void *cp_sorted_hash_insert(cp_sorted_hash *** *table* **,**

**void *** *key* **, void *** *value* **);  
void *cp_sorted_hash_delete(cp_sorted_hash *** *table* **, void *** *key* **);  
void *cp_sorted_hash_get(cp_sorted_hash *** *table* **, void *** *key* **);  
int cp_sorted_hash_contains(cp_sorted_hash *** *table* **, void *** *key* **);**

**int cp_sorted_hash_callback_preorder(cp_sorted_hash *** *table* **,**

**cp_callback_fn** *callback* **, void *** *prm* **);  
int cp_sorted_hash_callback(cp_sorted_hash *** *table* **,**

**cp_callback_fn** *callback* **, void *** *prm* **);  
int cp_sorted_hash_callback_postorder(cp_sorted_hash *** *table* **,**

**cp_callback_fn** *callback* **, void *** *prm* **);**

**int cp_sorted_hash_count(cp_sorted_hash *** *table* **);**

**int cp_sorted_hash_lock(cp_sorted_hash *** *table* **, int** *type* **);  
int cp_sorted_hash_rdlock(cp_sorted_hash *** *table* **);  
int cp_sorted_hash_wrlock(cp_sorted_hash *** *table* **);  
int cp_sorted_hash_unlock(cp_sorted_hash *** *table* **);**

**int cp_sorted_hash_get_mode(cp_sorted_hash *** *table* **);  
int cp_sorted_hash_set_mode(cp_sorted_hash *** *table* **, int** *mode* **);  
int cp_sorted_hash_unset_mode(cp_sorted_hash *** *table* **, int** *mode* **);**

## See Also

**[cp_hashtable](https://linux.die.net/man/3/cp_hashtable)** (3), **[cp_sorted_hash_create](https://linux.die.net/man/3/cp_sorted_hash_create)** (3), **[cp_sorted_hash_destroy](https://linux.die.net/man/3/cp_sorted_hash_destroy)** (3), **[cp_sorted_hash_insert](https://linux.die.net/man/3/cp_sorted_hash_insert)** (3), **[cp_sorted_hash_delete](https://linux.die.net/man/3/cp_sorted_hash_delete)** (3), **[cp_sorted_hash_callback](https://linux.die.net/man/3/cp_sorted_hash_callback)** (3), **[cp_sorted_hash_set_mode](https://linux.die.net/man/3/cp_sorted_hash_set_mode)** (3), **[cp_sorted_hash_lock](https://linux.die.net/man/3/cp_sorted_hash_lock)** (3), **[cp_sorted_hash_count](https://linux.die.net/man/3/cp_sorted_hash_count)** (3)

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESECa7Qo8l4cI2h0pmnh3jkNs&pixel=true) ![https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/e4ddd49a8ba64f0cbe7648bc8fe04bfc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/e4ddd49a8ba64f0cbe7648bc8fe04bfc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/c84834c6f1d14225a523f0c445680b03-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/c84834c6f1d14225a523f0c445680b03-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/4f43cc9f36c54f1ea06be62091a28edb-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/4f43cc9f36c54f1ea06be62091a28edb-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRCiZPtpl-RtNHDhEUuVKzV2-cJo0gkP6QyhQfjSixICoq_fFhTJRxIO7e_F3HforKJ6t5sglb0w9ynLAay6XkG0nG7XA)