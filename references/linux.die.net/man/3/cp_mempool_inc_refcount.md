---
title: cp_mempool_inc_refcount(3) - Linux man page
source: "https://linux.die.net/man/3/cp_mempool_inc_refcount"
---

# cp_mempool_inc_refcount(3) - Linux man page

## Name

cp_mempool_inc_refcount - increase the reference count on a memory pool

## Synopsis

#include <cprops/mempool.h>

**int cp_mempool_inc_refcount(cp_mempool *** *pool* **);**

## Description

**cp_mempool_inc_refcount** increases the reference count on a memory pool. This is used internally by ***[cp_shared_mempool](https://linux.die.net/man/3/cp_shared_mempool)** (3)* to coordinate the sharing of a memory pool between otherwise uncoordinated clients.

## Return Value

zero on success or non-zero on locking failure if **COLLECTION_MODE_NOSYNC** is not set.

## See Also

***[cp_mempool_create](https://linux.die.net/man/3/cp_mempool_create)** (3)* , ***[cp_mempool_alloc](https://linux.die.net/man/3/cp_mempool_alloc)** (3)* , ***[cp_mempool_free](https://linux.die.net/man/3/cp_mempool_free)** (3)* , ***[cp_mempool_destroy](https://linux.die.net/man/3/cp_mempool_destroy)** (3)* , ***[cp_shared_mempool](https://linux.die.net/man/3/cp_shared_mempool)** (3)*