---
title: cp_mempool_free(3) - Linux man page
source: "https://linux.die.net/man/3/cp_mempool_free"
---

# cp_mempool_free(3) - Linux man page

## Name

cp_mempool_free - return memory block to a memory pool

## Synopsis

#include <cprops/mempool.h>

**int cp_mempool_free(cp_mempool * const** *pool* **, void *** *data* **);**

## Description

**cp_mempool_free** returns a memory chunk obtained from **cp_mempool_alloc** or **cp_mempool_calloc** to the memory pool for reuse. Note that this does not actually release the memory block to the operating system. Memory allocated by cp_mempool is only returned to the operating system on pool destruction.

## Return Value

zero on success or non-zero on locking failure if **COLLECTION_MODE_NOSYNC** is not set.

## See Also

***[cp_mempool_create](https://linux.die.net/man/3/cp_mempool_create)** (3)* , ***[cp_mempool_alloc](https://linux.die.net/man/3/cp_mempool_alloc)** (3)* , ***[cp_mempool_destroy](https://linux.die.net/man/3/cp_mempool_destroy)** (3)* , ***[cp_shared_mempool](https://linux.die.net/man/3/cp_shared_mempool)** (3)*

## Referenced By

**[cp_mempool](https://linux.die.net/man/3/cp_mempool)** (3), **[cp_mempool_inc_refcount](https://linux.die.net/man/3/cp_mempool_inc_refcount)** (3)