---
title: cp_vector_set_element(3) - Linux man page
source: "https://linux.die.net/man/3/cp_vector_set_element"
---

# cp_vector_set_element(3) - Linux man page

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