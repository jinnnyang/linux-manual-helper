---
title: array_start(3) - Linux man page
source: "https://linux.die.net/man/3/array_start"
---

# array_start(3) - Linux man page

## Name

array_start - get pointer to first element in array

## Syntax

**#include <array.h>**

void* **array_start** (array* *x* );

array *x* ;  
*t* * *p* = array_start(& *x* );

## Description

array_start is the same as array_get with *pos* equal to 0.

## See Also

***[array_allocate](https://linux.die.net/man/3/array_allocate)** (3)* , ***[array_get](https://linux.die.net/man/3/array_get)** (3)* , ***[array_fail](https://linux.die.net/man/3/array_fail)** (3)*

## Referenced By

**[array](https://linux.die.net/man/3/array)** (3)