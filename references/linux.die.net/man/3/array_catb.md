---
title: "array_catb(3): append bytes to array - Linux man page"
source: "https://linux.die.net/man/3/array_catb"
---

# array_catb(3) - Linux man page

## Name

array_catb - append bytes to an array

## Syntax

**#include <array.h>**

void **array_catb** (array* *x* ,const char* *y* ,int64 *len* );

array *x* ;  
const char* *y* ;  
int64 *len* ;  
array_catb(& *x* , *y* , *len* );

## Description

array_catb appends the bytes *y* [0], *y* [1], ..., *y* [ *len* -1] to the array *x* . It handles failure in the same way as array_cat.

## See Also

***[array_allocate](https://linux.die.net/man/3/array_allocate)** (3)* , ***[array_get](https://linux.die.net/man/3/array_get)** (3)* , ***[array_fail](https://linux.die.net/man/3/array_fail)** (3)* , ***[array_reset](https://linux.die.net/man/3/array_reset)** (3)* , ***[array_cat](https://linux.die.net/man/3/array_cat)** (3)* , ***[array_cats](https://linux.die.net/man/3/array_cats)** (3)* , ***[array_cats0](https://linux.die.net/man/3/array_cats0)** (3)* , ***[array_cate](https://linux.die.net/man/3/array_cate)** (3)*

## Referenced By

**[array_cat0](https://linux.die.net/man/3/array_cat0)** (3)