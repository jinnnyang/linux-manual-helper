---
title: "cp_hashlist_append(3): add mapping to hashlist - Linux man pagetemu"
source: "https://linux.die.net/man/3/cp_hashlist_append"
---

# cp_hashlist_append(3) - Linux man page

## Name

cp_hashlist_insert, cp_hashlist_insert_by_option, cp_hashlist_append, cp_hashlist_append_by_option - add a mapping to a hashlist

## Synopsis

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESENbAs0rEnkQTtXjdf-AN6-0&pixel=true) ![https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/469a315ffbe74599974f3c4bef31e538-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/469a315ffbe74599974f3c4bef31e538-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/b3307394-d7de-4ccd-bbbf-fe630fe0576e.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/b3307394-d7de-4ccd-bbbf-fe630fe0576e.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSaMC7w81BH9B4mFnyowlk8Wnb2FxVGXiZ4TxlM5jfqutRIyCCG6nOvBta75SrQhoyWEjoBvQfsxw9gbBpqgBfWwRemQw)

**#include <cprops/hashlist.h>**

**void *cp_hashlist_insert(cp_hashlist *** *list* **, void *** *key* **, void *** *value* **);  
void *cp_hashlist_insert_by_option(cp_hashlist *** *list* **,**

**void *** *key* **, void *** *value* **, int** *mode* **);  
void *cp_hashlist_append(cp_hashlist *** *list* **, void *** *key* **, void *** *value* **);  
void *cp_hashlist_append_by_option(cp_hashlist *** *list* **, void *** *key* **, void *** *value* **, int** *mode* **);**

## Description

**cp_hashlist_insert** adds a mapping from *key* to *value* using the current mode on *list* . The new mapping is prepended to the list. The effect of various mode bits is as follows:

**COLLECTION_MODE_DEEP** - if a mapping for *key* already exists, the
: destructor functions are called on the existing *key* and *value* and they are replaced with the new settings - unless **COLLECTION_MODE_MULTIPLE_VALUES** is set.

**COLLECTION_MODE_MULTIPLE_VALUES** - allows multiple mappings for a given
: key.

**COLLECTION_MODE_COPY** - the copy functions specified on list creation
: are used to store copies of the *key* and *value* .

**COLLECTION_MODE_NOSYNC** - no locking is performed on insertion.
**COLLECTION_MODE_NORESIZE** - a resize will not be triggered even if the
: fill factor exceeds the maximum setting for the internal table.

**cp_hashlist_insert_by_option** allows specifying a **mode** setting overriding the current list mode, with the exception that the **COLLECTION_MODE_NOSYNC** bit on the *option* parameter has no effect.

**cp_hashlist_append** and **cp_hashlist_append_by_option** are similar to **cp_hashlist_insert** and **cp_hashlist_insert_by_option** respectively, with the difference that the new mapping is appended to the list.

## Return Value

insertion functions return a pointer to the actual inserted value, which may be different to the *value* parameter if **COLLECTION_MODE_COPY** is set, or **NULL** if the insertion failed.

## Errors

**EINVAL** the **COLLECTION_MODE_MULTIPLE_VALUES** mode bit is not set and

: a mapping for *key* already exists

**ENOMEM** an internal allocation failed.

## See Also

**[cp_hashlist](https://linux.die.net/man/3/cp_hashlist)** (3), **[cp_hashlist_get](https://linux.die.net/man/3/cp_hashlist_get)** (3), **[cp_hashlist_set_mode](https://linux.die.net/man/3/cp_hashlist_set_mode)** (3), **[cp_hashlist_set_max_fill_factor](https://linux.die.net/man/3/cp_hashlist_set_max_fill_factor)** (3)