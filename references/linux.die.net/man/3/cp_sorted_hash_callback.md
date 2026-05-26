---
title: cp_sorted_hash_callback(3) - Linux man page
source: "https://linux.die.net/man/3/cp_sorted_hash_callback"
---

# cp_sorted_hash_callback(3) - Linux man page

## Name

cp_sorted_hash_insert, cp_sorted_hash_get, cp_sorted_hash_delete, cp_sorted_hash_contains, cp_sorted_hash_callback, cp_sorted_hash_count - ordered hash table operations

## Synopsis

#include <cprops/sorted_hash.h>

**void *cp_sorted_hash_insert(cp_sorted_hash *** *table* **,**

**void *** *key* **, void *** *value* **);  
void *cp_sorted_hash_delete(cp_sorted_hash *** *table* **, void *** *key* **);  
void *cp_sorted_hash_get(cp_sorted_hash *** *table* **, void *** *key* **);  
int cp_sorted_hash_contains(cp_sorted_hash *** *table* **, void *** *key* **);**

**int cp_sorted_hash_callback(cp_sorted_hash *** *table* **, cp_callback_fn** *callback* **, void *** *prm* **);**

**int cp_sorted_hash_count(cp_sorted_hash *** *table* **);**

## Description

**cp_sorted_hash_insert** adds a mapping for the given *key* to the given *value* . If a mapping for the given key already exists and COLLECTION_MODE_MULTIPLE_VALUES is not set, the current mapping is replaced, and, if COLLECTION_MODE_DEEP is set, the old mapping key and value are destroyed. If COLLECTION_MODE_MULTIPLE_VALUES is set, the new value is added to the existing values mapped to the given key. By default COLLECTION_MODE_MULTIPLE_VALUES is not set.  
If COLLECTION_MODE_COPY is set, the given *key* and *value* parameters are copied before being inserted. Unless COLLECTION_MODE_NOSYNC is set, the insert function will write-lock the table before performing the insertion.

**cp_sorted_hash_get** returns the current mapping for the requested *key* or NULL if none exists. Unless COLLECTION_MODE_NOSYNC is set, the table is read-locked. If COLLECTION_MODE_MULTIPLE_VALUES is set, the returned value is a **[cp_vector](https://linux.die.net/man/3/cp_vector)** (3) object containing all values for the given key.

**cp_sorted_hash_delete** removes the current mapping for the given *key* and returns the *value* associated to it or NULL if there was no mapping for the given key. The return value is usable to indicate that a deletion has taken place. Note that the returned pointer may be invalid if COLLECTION_MODE_DEEP is set and the table has a non-null value destructor function set. Unless COLLECTION_MODE_NOSYNC is set, the deletion function write-locks the table.

**cp_sorted_hash_contains** returns non-zero if the table contains a mapping for the given *key* or zero if not.

**cp_sorted_hash_callback** performs an in-order scan of the table by mapping comparison order, invoking the given callback function with each mapping and the given parameter. The callback iteration is terminated if the callback function returns non-zero. The prototype for the callback function is as follows:

```
int callback_fn(void *entry, void *client_prm);
```

The callback function is invoked iteratively with *entry* pointing to the current table node. Here is an example callback function implementation, which prints the key and value addresses for each mapping:

```
int callback(void *entry, void *prm)
{
    cp_mapping *mapping = entry;
    printf("key %p, value %p0, mapping->key, mapping->value);
    return 0;
}
```

**cp_sorted_hash_count** returns the number of mappings currently stored in a table.

## Return Value

**cp_sorted_hash_insert** and **cp_sorted_hash_delete** return the affected value on success or NULL on failure. **cp_sorted_hash_get** returns the value mapped to the requested key or NULL on failure or if no such mapping exists.

Note that these functions may fail if locking fails. This means that for a synchronized table (ie COLLECTION_MODE_NOSYNC not set), cp_sorted_hash_get could return NULL although a mapping actually exists. Applications should check errno to determine whether no mapping was found (errno not set) or locking has failed (errno will be set to EBUSY, EINVAL or EDEADLK).

**cp_sorted_hash_contains** returns non-zero if the table contains a mapping for the requested key or zero if no mapping was found or on locking errors - see above.

**cp_sorted_hash_callback** returns 0 if the iteration completes successfully, -1 on locking errors, or the non-zero value returned by the callback function causing the iteration to abort.

**cp_sorted_hash_count** returns the number of mappings currently stored.

## See Also

**[cp_hashtable](https://linux.die.net/man/3/cp_hashtable)** (3), **[cp_sorted_hash_create](https://linux.die.net/man/3/cp_sorted_hash_create)** (3), **[cp_sorted_hash_set_mode](https://linux.die.net/man/3/cp_sorted_hash_set_mode)** (3), **[cp_sorted_hash_lock](https://linux.die.net/man/3/cp_sorted_hash_lock)** (3)

## Referenced By

**[cp_sorted_hash](https://linux.die.net/man/3/cp_sorted_hash)** (3), **[cp_sorted_hash_destroy](https://linux.die.net/man/3/cp_sorted_hash_destroy)** (3)