---
title: "array_fail(3): switch array to have failed - Linux man page"
source: "https://linux.die.net/man/3/array_fail"
---

# array_fail(3) - Linux man page

## Name

array_fail - switch array to have failed

## Syntax

**#include <array.h>**

void **array_fail** (array* *x* );

array *x* ;  
array_fail(& *x* );

## Description

If *x* is allocated, array_fail frees the region that *x* points to, and switches *x* to have failed.

If *x* is unallocated, array_fail simply switches *x* to have failed.

If *x* has already failed, array_fail has no effect.

## See Also

***[array_allocate](https://linux.die.net/man/3/array_allocate)** (3)* , ***[array_reset](https://linux.die.net/man/3/array_reset)** (3)*

## Referenced By

**[array](https://linux.die.net/man/3/array)** (3), **[array_bytes](https://linux.die.net/man/3/array_bytes)** (3), **[array_cat](https://linux.die.net/man/3/array_cat)** (3), **[array_cat0](https://linux.die.net/man/3/array_cat0)** (3), **[array_catb](https://linux.die.net/man/3/array_catb)** (3), **[array_cate](https://linux.die.net/man/3/array_cate)** (3), **[array_cats](https://linux.die.net/man/3/array_cats)** (3), **[array_cats0](https://linux.die.net/man/3/array_cats0)** (3), **[array_equal](https://linux.die.net/man/3/array_equal)** (3), **[array_get](https://linux.die.net/man/3/array_get)** (3), **[array_length](https://linux.die.net/man/3/array_length)** (3), **[array_start](https://linux.die.net/man/3/array_start)** (3), **[array_trunc](https://linux.die.net/man/3/array_trunc)** (3), **[array_truncate](https://linux.die.net/man/3/array_truncate)** (3)