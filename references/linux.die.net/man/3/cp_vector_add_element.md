---
title: cp_vector_add_element(3) - Linux man pagetemu
source: "https://linux.die.net/man/3/cp_vector_add_element"
---

# cp_vector_add_element(3) - Linux man page

## Name

cp_vector_add_element, cp_vector_set_element - add / set an element in a vector

## Synopsis

#include <cprops/vector.h>

**void *cp_vector_add_element(cp_vector *** *vector* **, void *** *element* **);**

**void *cp_vector_set_element(cp_vector *** *vector* **, int** *index* **,**

**void *** *element* **);**

## Description

**cp_vector_add_element** appends the entry *element* to the given *vector* , extending the internal storage size if necessary.

**cp_vector_set_element** sets the element at the given *index* to the given value, allocating additional internal storage if *index* is greater than the current vector size. If an entry already exists at the specified index, the *COLLECTION_MODE_DEEP* mode bit is set and the item destructor function is not NULL, the item destructor function is called upon the existing entry.

## Return Value

the inserted item on success or NULL on failure.

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEC9cZxwDS4frsMeUy7RN31w&pixel=true) ![https://img.kwcdn.com/product/fancy/c7840b08-0ba8-42b4-8f1d-334cb461a88e.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/c7840b08-0ba8-42b4-8f1d-334cb461a88e.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/local-image/s118/21a4885b68/46b114e3-814f-4558-ba66-ab1310a55135_1024x1024.png?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/local-image/s118/21a4885b68/46b114e3-814f-4558-ba66-ab1310a55135_1024x1024.png?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/f53d5567-0223-4e99-a421-69b15946d242.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/f53d5567-0223-4e99-a421-69b15946d242.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/8dd48d52-d0b5-463c-8d8e-1a74cac6cc9c.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/8dd48d52-d0b5-463c-8d8e-1a74cac6cc9c.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaS2_8Jg3upJ4iMG9iEtnpVoK9i1nZzDLFpYiupoIdv3JSHE4-SwJ8tnDgGUtdOMitX1kruWWRhM8fEyNv17CXNTgHm7UQ)