---
title: "cp_hashlist_lock(3): hashlist locking functions - Linux man page"
source: "https://linux.die.net/man/3/cp_hashlist_lock"
---

# cp_hashlist_lock(3) - Linux man page

## Name

cp_hashlist_lock, cp_hashlist_unlock, cp_hashlist_rd_lock, cp_hashlist_wrlock - hashlist locking functions

## Synopsis

**#include <cprops/hashlist.h>**

**int cp_hashlist_lock(cp_hashlist *** *list* **, int** *type* **);**  
**int cp_hashlist_unlock(cp_hashlist *** *list* **);**  
**int cp_hashlist_rdlock(cp_hashlist *** *list* **);**  
**int cp_hashlist_wrlock(cp_hashlist *** *list* **);**

## Description

**cp_hashlist_lock** attempts a lock of the type given in *type* . Possible lock types are **COLLECTION_LOCK_READ** , which allows other threads to read concurrently, **COLLECTION_LOCK_WRITE** , which grants exclusive access or **COLLECTION_LOCK_NONE** which has no effect. Unless COLLECTION_MODE_NOSYNC is set, single list operations are synchronized and do not require explicit locking. Explicit locking is required for transaction-like operations where several list operations must complete as a group before allowing other threads to access the list. Once a thread has obtained the list lock, subsequent list operations on this thread will not attempt to perform additional locking, but will attempt locking on other threads. The application is responsible for performing the correct type of locking - if any changes may be made to list content, the list must be locked for writing; Otherwise it may be locked for reading.

**cp_hashlist_unlock** releases a lock previously acquired with **cp_hashlist_lock** . **cp_hashlist_rdlock** and **cp_hashlist_wrlock** are the same as calling **cp_hashlist_lock** with **COLLECTION_LOCK_READ** and **COLLECTION_LOCK_WRITE** respectively.

## Return Value

locking functions return 0 on success or a non-zero error code on failure.

## Errors

**EINVAL**
: the *list* was instantiated with **COLLECTION_MODE_NOSYNC** or an invalid lock *type* code was given.

Other error codes may be returned from the underlying synchronization api.

## See Also

***[pthread_rwlock_rdlock](https://linux.die.net/man/3/pthread_rwlock_rdlock)** (3)* , ***[pthread_rwlock_wrlock](https://linux.die.net/man/3/pthread_rwlock_wrlock)** (3)* , ***[cp_hashlist](https://linux.die.net/man/3/cp_hashlist)** (3)*