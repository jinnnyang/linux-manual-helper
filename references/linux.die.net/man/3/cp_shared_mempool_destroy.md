---
title: cp_shared_mempool_destroy(3) - Linux man page
source: "https://linux.die.net/man/3/cp_shared_mempool_destroy"
---

# cp_shared_mempool_destroy(3) - Linux man page

## Name

cp_shared_mempool_destroy - deallocate a shareable memory pool

## Synopsis

#include <cprops/mempool.h>

**void cp_shared_mempool_destroy(cp_shared_mempool *** *pool* **);**

## Description

**cp_shared_mempool_destroy** deallocates a shared memory pool created with ***[cp_shared_mempool_create](https://linux.die.net/man/3/cp_shared_mempool_create)** (3)* or ***[cp_shared_mempool_create_by_option](https://linux.die.net/man/3/cp_shared_mempool_create_by_option)** (3)* , its internal memory pools and all associated memory.

## See Also

***[cp_shared_mempool_create](https://linux.die.net/man/3/cp_shared_mempool_create)** (3)* , ***[cp_mempool](https://linux.die.net/man/3/cp_mempool)** (3)*

## Referenced By

**[cp_shared_mempool](https://linux.die.net/man/3/cp_shared_mempool)** (3), **[cp_shared_mempool_register](https://linux.die.net/man/3/cp_shared_mempool_register)** (3)