---
title: array_length(3) - Linux man page
source: "https://linux.die.net/man/3/array_length"
---

# array_length(3) - Linux man page

## Name

array_length - get number of allocated members in array

## Syntax

**#include <array.h>**

int64 **array_length** (array* *x* ,uint64 *membersize* );

array *x* ;  
int64 members = array_length(& *x* ,sizeof( *t* ));

## Description

array_length returns the number of initialized bytes in *x* , divided by the size of *t* . In other words, array_get will succeed for positions 0 through array_length-1; it will fail for position array_length.

If *x* is unallocated, array_length and array_bytes return 0.

## See Also

***[array_allocate](https://linux.die.net/man/3/array_allocate)** (3)* , ***[array_get](https://linux.die.net/man/3/array_get)** (3)* , ***[array_fail](https://linux.die.net/man/3/array_fail)** (3)* , ***[array_bytes](https://linux.die.net/man/3/array_bytes)** (3)*