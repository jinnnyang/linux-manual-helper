---
title: array_bytes(3) - Linux man page
source: "https://linux.die.net/man/3/array_bytes"
---

# array_bytes(3) - Linux man page

## Name

array_bytes - get number of allocated members in array

## Syntax

**#include <array.h>**

int64 **array_bytes** (array* *x* );

array *x* ;  
int64 bytes = array_bytes(& *x* );

## Description

array_bytes returns the number of initialized bytes in *x* , without regard to *t* .

If *x* is unallocated, array_length and array_bytes return 0.

## See Also

***[array_allocate](https://linux.die.net/man/3/array_allocate)** (3)* , ***[array_get](https://linux.die.net/man/3/array_get)** (3)* , ***[array_fail](https://linux.die.net/man/3/array_fail)** (3)* , ***[array_length](https://linux.die.net/man/3/array_length)** (3)*