---
title: "array_equal(3): compare two arrays for equality - Linux man page"
source: "https://linux.die.net/man/3/array_equal"
---

# array_equal(3) - Linux man page

## Name

array_equal - compare two arrays for equality

## Syntax

**#include <array.h>**

int **array_equal** (array* *x* ,array* *y* );

array *x* ;  
array *y* ;  
array_equal(& *x* ,& *y* );

## Description

array_equal returns nonzero if x and y have the same contents: i.e.,

- *x* and *y* are both unallocated; or
- *x* is unallocated, *y* is allocated, and *y* has no initialized bytes; or
- *x* is allocated, *y* is unallocated, and *x* has no initialized bytes; or
- *x* and *y* are both allocated and have the same sequence of initialized bytes.

Otherwise it returns 0.

## See Also

***[array_allocate](https://linux.die.net/man/3/array_allocate)** (3)* , ***[array_get](https://linux.die.net/man/3/array_get)** (3)* , ***[array_fail](https://linux.die.net/man/3/array_fail)** (3)* , ***[array_reset](https://linux.die.net/man/3/array_reset)** (3)*