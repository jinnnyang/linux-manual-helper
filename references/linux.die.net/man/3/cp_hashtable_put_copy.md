---
title: cp_hashtable_put_copy(3) - Linux man pagetemu
source: "https://linux.die.net/man/3/cp_hashtable_put_copy"
---

# cp_hashtable_put_copy(3) - Linux man page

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

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEKzkZPQA1SojFuFzmf2WisU&pixel=true) ![https://img.kwcdn.com/product/fancy/875a47d7-7ac5-4aad-89d6-c6bc3af112d9.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/875a47d7-7ac5-4aad-89d6-c6bc3af112d9.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/682243a23226439882cae59598c5d049-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/682243a23226439882cae59598c5d049-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/local-image/s118/21a4885b68/46b114e3-814f-4558-ba66-ab1310a55135_1024x1024.png?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/local-image/s118/21a4885b68/46b114e3-814f-4558-ba66-ab1310a55135_1024x1024.png?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)