---
title: "array_cat0(3): append 0 byte to array - Linux man page"
source: "https://linux.die.net/man/3/array_cat0"
---

# array_cat0(3) - Linux man page

## Name

array_cat0 - append 0 byte to an array

## Syntax

**#include <array.h>**

void **array_cat0** (array* *x* );

array *x* ;  
array_cat0(& *x* );

## Description

array_cat0 appends a 0-byte to the array *x* .

array_cat0 handles failure in the same way as array_cat.

## See Also

***[array_allocate](https://linux.die.net/man/3/array_allocate)** (3)* , ***[array_get](https://linux.die.net/man/3/array_get)** (3)* , ***[array_fail](https://linux.die.net/man/3/array_fail)** (3)* , ***[array_reset](https://linux.die.net/man/3/array_reset)** (3)* , ***[array_cat](https://linux.die.net/man/3/array_cat)** (3)* , ***[array_catb](https://linux.die.net/man/3/array_catb)** (3)* , ***[array_cats](https://linux.die.net/man/3/array_cats)** (3)* , ***[array_cats0](https://linux.die.net/man/3/array_cats0)** (3)* , ***[array_cate](https://linux.die.net/man/3/array_cate)** (3)*