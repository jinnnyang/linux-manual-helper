---
title: "array_reset(3): deallocate array - Linux man page"
source: "https://linux.die.net/man/3/array_reset"
---

# array_reset(3) - Linux man page

## Name

array_reset - deallocate array

## Syntax

**#include <array.h>**

void **array_reset** (array* *x* );

array *x* ;  
array_reset(& *x* );

## Description

If *x* is allocated, array_reset frees the region that *x* points to, and switches *x* to being unallocated.

If *x* x has failed, array_reset simply switches *x* to being unallocated.

If *x* x is unallocated, array_reset has no effect.

## See Also

***[array_allocate](https://linux.die.net/man/3/array_allocate)** (3)* , ***[array_get](https://linux.die.net/man/3/array_get)** (3)* , ***[array_fail](https://linux.die.net/man/3/array_fail)** (3)* , ***[array_trunc](https://linux.die.net/man/3/array_trunc)** (3)* , ***[array_truncate](https://linux.die.net/man/3/array_truncate)** (3)*

## Referenced By

**[array_cat](https://linux.die.net/man/3/array_cat)** (3), **[array_cat0](https://linux.die.net/man/3/array_cat0)** (3), **[array_catb](https://linux.die.net/man/3/array_catb)** (3), **[array_cate](https://linux.die.net/man/3/array_cate)** (3), **[array_cats](https://linux.die.net/man/3/array_cats)** (3), **[array_cats0](https://linux.die.net/man/3/array_cats0)** (3), **[array_equal](https://linux.die.net/man/3/array_equal)** (3)