---
title: cp_hashtable_put_safe(3) - Linux man pagetemu
source: "https://linux.die.net/man/3/cp_hashtable_put_safe"
---

# cp_hashtable_put_safe(3) - Linux man page

## Name

cp_hashtable_put, cp_hashtable_put_by_option, cp_hashtable_put_safe, cp_hashtable_put_copy - add an entry to a hashtable

## Synopsis

**#include <cprops/hashtable.h>**

**void *cp_hashtable_put(cp_hashtable *** *table* **, void *** *key* **, void *** *value* **);  
void *cp_hashtable_put_by_option(cp_hashtable *** *table* **, void *** *key* **,**

**void *** *value* **, int** *mode* **);**

**void *cp_hashtable_put_safe(cp_hashtable *** *table* **, void *** *key* **,**

**void *** *value* **);**

**void *cp_hashtable_put_copy(cp_hashtable *** *table* **, void *** *key* **,**

**void *** *value* **);**

## Description

**cp_hashtable_put** adds a mapping from *key* to *value* using the current mode on *table* . The effect of various mode bits is as follows:

**COLLECTION_MODE_DEEP** - if a mapping for *key* already exists, the
: destructor functions are called on the existing *key* and *value* and they are replaced with the new settings - unless **COLLECTION_MODE_MULTIPLE_VALUES** is set.

**COLLECTION_MODE_MULTIPLE_VALUES** - allows multiple mappings for a given
: key.

**COLLECTION_MODE_COPY** - the copy functions specified on table creation
: are used to store copies of the *key* and *value* .

**COLLECTION_MODE_NOSYNC** - no locking is performed on insertion.
**COLLECTION_MODE_NORESIZE** - a resize will not be triggered even if the
: fill factor exceeds the maximum setting for the table.

**cp_hashtable_put_by_option** allows specifying a **mode** setting overriding the current table mode, with the exception that the **COLLECTION_MODE_NOSYNC** bit on the *option* parameter has no effect.

**cp_hashtable_put_safe** has the effect of an insertion with the **COLLECTION_MODE_DEEP** bit set. **cp_hashtable_put_copy** has the effect of an insertion with the **COLLECTION_MODE_COPY** bit set.

## Return Value

insertion functions return a pointer to the actual inserted value, which may be different to the *value* parameter if **COLLECTION_MODE_COPY** is set, or **NULL** if the insertion failed.

## Errors

**ENOMEM** - an internal allocation failed.

## See Also

**[cp_hashtable](https://linux.die.net/man/3/cp_hashtable)** (3), **[cp_hashtable_get](https://linux.die.net/man/3/cp_hashtable_get)** (3), **[cp_hashtable_set_mode](https://linux.die.net/man/3/cp_hashtable_set_mode)** (3), **[cp_hashtable_set_max_fill_factor](https://linux.die.net/man/3/cp_hashtable_set_max_fill_factor)** (3)

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEKzkZPQA1SojFuFzmf2WisU&pixel=true) ![https://img.kwcdn.com/product/open/35e1f56df51e4f84ae13d795f99fc90b-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/35e1f56df51e4f84ae13d795f99fc90b-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/0feffb95a4384c599a1484f753eaf00f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/0feffb95a4384c599a1484f753eaf00f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/8b937692-001e-4139-b44f-e6f54635e0d8.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/8b937692-001e-4139-b44f-e6f54635e0d8.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQE9ANHjG0wKwlfmMVCmkIlnJGYcy8cxijDwZ9c0cNlJ_nHMEcACRQ5JXZpN5ozJhYPc_LdIDcYb1qNt8Pd-rb0aJFkxQ)