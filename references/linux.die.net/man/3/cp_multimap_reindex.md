---
title: cp_multimap_reindex(3) - Linux man page
source: "https://linux.die.net/man/3/cp_multimap_reindex"
---

# cp_multimap_reindex(3) - Linux man page

## Name

cp_multimap_reindex - reposition an entry in a multimap after changing key field values

## Synopsis

#include <cprops/multimap.h>

**int cp_multimap_reindex(cp_multimap *** *map* **, void *** *before* **, void *** *after* **);**

## Description

**cp_multimap_reindex** must be called to correctly reposition an entry when changing fields that affect entry placement with reference to map indices. This requires creating a new entry with the modified value. Reindexing removes the old entry from the map and inserts the new entry instead.

## Return Value

**cp_multimap_reindex** return zero on success or non-zero on error. Possible error codes are **CP_LOCK_FAILED** on locking failure or **CP_UNIQUE_INDEX_VIOLATION** if the modified value can not be reconciled with existing index constraints.

## See Also

***[cp_multimap_insert](https://linux.die.net/man/3/cp_multimap_insert)** (3)* , ***[cp_multimap_contains](https://linux.die.net/man/3/cp_multimap_contains)** (3)* , ***[cp_multimap_remove](https://linux.die.net/man/3/cp_multimap_remove)** (3)*

## Referenced By

**[cp_multimap](https://linux.die.net/man/3/cp_multimap)** (3)