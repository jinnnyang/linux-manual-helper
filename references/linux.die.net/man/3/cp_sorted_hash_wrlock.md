---
title: cp_sorted_hash_wrlock(3) - Linux man page
source: "https://linux.die.net/man/3/cp_sorted_hash_wrlock"
---

# cp_sorted_hash_wrlock(3) - Linux man page

## Name

cp_sorted_hash_lock, cp_sorted_hash_rdlock, cp_sorted_hash_wrlock, cp_sorted_hash_unlock - acquire / release a lock on an ordered hash table

## Synopsis

#include <cprops/sorted_hash.h>

**int cp_sorted_hash_lock(cp_sorted_hash *** *table* **, int** *type* **);**  
**int cp_sorted_hash_rdlock(cp_sorted_hash *** *table* **);**  
**int cp_sorted_hash_wrlock(cp_sorted_hash *** *table* **);**  
**int cp_sorted_hash_unlock(cp_sorted_hash *** *table* **);**

## Description

**cp_sorted_hash_lock** locks the table for reading if *type* is **COLLECTION_LOCK_READ** or for writing if *type* is **COLLECTION_LOCK_WRITE** . The table mode may not have **COLLECTION_MODE_NOSYNC** set prior to locking. Explicit locking isn't required for single table operations (insertion, retrieval, deletion) which perform locking on their own but rather for transaction-like operations. To prevent other threads from accessing the table while performing a series of mapping insertion, removal and lookup operations, the table must be explicitly locked first. Tree operation functions will not attempt locking if the current thread owns the table lock. This prevents deadlocks but leaves the responsibility for using the correct kind of locking with the application: if there's any possibility the application could change the table structure in the transaction, the table must be write locked. Actions which change the table structure are insertion and deletion, and, in the case of splay tables, lookups as well. The cp_sorted_hash_callback functions however scan the table structure without changing mapping ordering and could be read-locked.

Calls to **cp_sorted_hash_lock** must be coupled with calls to **cp_sorted_hash_unlock** after the operation is completed.

**cp_sorted_hash_rdlock(table)** is a synonym for cp_sorted_hash_lock(table, COLLECTION_LOCK_READ).  
**cp_sorted_hash_wrlock(table)** is a synonym for cp_sorted_hash_lock(table, COLLECTION_LOCK_WRITE).

## Return Value

**cp_sorted_hash_lock** , **cp_sorted_hash_rdlock** and **cp_sorted_hash_wrlock** return 0 on success, EINVAL if COLLECTION_MODE_NOSYNC is set or -1 if locking fails.  
**cp_sorted_hash_unlock** returns 0 on success or -1 if unlocking fails.

## See Also

***[cp_hashtable](https://linux.die.net/man/3/cp_hashtable)** (3)* , ***[cp_sorted_hash_create](https://linux.die.net/man/3/cp_sorted_hash_create)** (3)* , ***[cp_sorted_hash_insert](https://linux.die.net/man/3/cp_sorted_hash_insert)** (3)* , ***[cp_sorted_hash_set_mode](https://linux.die.net/man/3/cp_sorted_hash_set_mode)** (3)*