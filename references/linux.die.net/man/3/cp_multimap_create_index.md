---
title: cp_multimap_create_index(3) - Linux man page
source: "https://linux.die.net/man/3/cp_multimap_create_index"
---

# cp_multimap_create_index(3) - Linux man page

## Name

cp_multimap_create_index - add an index on a multimap

## Synopsis

#include <cprops/multimap.h>

**cp_index *cp_multimap_create_index(cp_multimap *** *map* **,**

**cp_index_type** *type* **, cp_key_fn** *key* **, cp_compare_fn** *cmp* **, int *** *err* **);**

## Description

**cp_multimap_create_index** creates an index on an existing multimap.

*type* may be one of **CP_UNIQUE** or **CP_MULTIPLE** .

## Return Value

**cp_multimap_create_index** returns the newly created index or NULL on error. If the *err* parameter is not NULL, the integer it points to is set to **CP_MEMORY_ALLOCATION_FAILURE** on allocation failure, or **CP_EXISTS** if an index with the same key and comparison functions already exists.

## Referenced By

**[cp_multimap](https://linux.die.net/man/3/cp_multimap)** (3), **[cp_multimap_callback](https://linux.die.net/man/3/cp_multimap_callback)** (3), **[cp_multimap_contains](https://linux.die.net/man/3/cp_multimap_contains)** (3), **[cp_multimap_create](https://linux.die.net/man/3/cp_multimap_create)** (3)