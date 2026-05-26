---
title: "array_get(3): pointer to nth element in array - Linux man page"
source: "https://linux.die.net/man/3/array_get"
---

# array_get(3) - Linux man page

## Name

array_get - get pointer to nth element in array

## Syntax

**#include <array.h>**

void* **array_get** (array* *x* , uint64 *membersize* , int64 *pos* );

array *x* ;  
int64 *pos* ;  
*t* * p = array_get(& *x* ,sizeof( *t* ), *pos* );

## Description

array_get is similar to array_allocate, but it does not allocate any extra bytes, and it does not initialize any extra bytes. It returns 0 if *x* is unallocated, for example, or if fewer than ( *pos* +1)*sizeof( *t* ) bytes are initialized.

## See Also

***[array_allocate](https://linux.die.net/man/3/array_allocate)** (3)* , ***[array_fail](https://linux.die.net/man/3/array_fail)** (3)* , ***[array_start](https://linux.die.net/man/3/array_start)** (3)*

## Referenced By

**[array](https://linux.die.net/man/3/array)** (3), **[array_bytes](https://linux.die.net/man/3/array_bytes)** (3), **[array_cat](https://linux.die.net/man/3/array_cat)** (3), **[array_cat0](https://linux.die.net/man/3/array_cat0)** (3), **[array_catb](https://linux.die.net/man/3/array_catb)** (3), **[array_cate](https://linux.die.net/man/3/array_cate)** (3), **[array_cats](https://linux.die.net/man/3/array_cats)** (3), **[array_cats0](https://linux.die.net/man/3/array_cats0)** (3), **[array_equal](https://linux.die.net/man/3/array_equal)** (3), **[array_length](https://linux.die.net/man/3/array_length)** (3), **[array_reset](https://linux.die.net/man/3/array_reset)** (3), **[array_trunc](https://linux.die.net/man/3/array_trunc)** (3), **[array_truncate](https://linux.die.net/man/3/array_truncate)** (3)