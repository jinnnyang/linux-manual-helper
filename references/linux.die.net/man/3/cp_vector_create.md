---
title: "cp_vector_create(3): create vector object - Linux man pagetemu"
source: "https://linux.die.net/man/3/cp_vector_create"
---

# cp_vector_create(3) - Linux man page

## Name

cp_vector_create, cp_vector_create_by_option - create a vector object

## Synopsis

#include <cprops/vector.h>

**cp_vector *cp_vector_create(int** *size* **);**

**cp_vector *cp_vector_create_by_option(int** *size* **,**

**int** *mode* **, cp_copy_fn** *copy_item* **, cp_destructor_fn** *free_item* **);**

**cp_vector *cp_vector_wrap(void **** *data* **, int** *len* **, int** *mode* **);**

## Description

**cp_vector_create_by_option** creates a vector with initial storage for *size* items with the given *mode* , using *copy_item* to copy items on insertion if *mode* has the **COLLECTION_MODE_COPY** bit set, and *free_item* to release items if *mode* has the **COLLECTION_MODE_DEEP** bit set.

**cp_vector_create** is equivalent to

```
cp_vector_create_by_mode(size, COLLECTION_MODE_MULTIPLE_VALUES,
                         NULL, NULL)
```
**cp_vector_wrap** creates a cp_vector object with the given *data* parameter as its content, setting the initial size to *size* and the operation mode to *mode* .

## Return Value

a newly created **cp_vector** on success or NULL on failure.

## See Also

**[cp_vector_destroy](https://linux.die.net/man/3/cp_vector_destroy)** (3), **[cp_vector_destroy_custom](https://linux.die.net/man/3/cp_vector_destroy_custom)** (3)

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEC9cZxwDS4frsMeUy7RN31w&pixel=true) ![https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/fb913d9b26fa571c527fce416c2e72fc.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/fb913d9b26fa571c527fce416c2e72fc.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/1ef5daf9fe37709c9497564be12a140d.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/1ef5daf9fe37709c9497564be12a140d.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/682243a23226439882cae59598c5d049-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/682243a23226439882cae59598c5d049-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/temu-avi/image-crop/845638fd-5cb3-4676-a118-450e5421f1b6.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/temu-avi/image-crop/845638fd-5cb3-4676-a118-450e5421f1b6.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaTy8mrTLdWyOTMxtELK0wWqIYYRWSdJ5OY7oJDTQEndEn0-eq0xuHhAc1ehV3gjvjGNbx9EAQQWL-ZNpt-qCgrCMb-U-g)