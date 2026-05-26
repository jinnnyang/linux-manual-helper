---
title: array_cate(3) - Linux man page
source: "https://linux.die.net/man/3/array_cate"
---

# array_cate(3) - Linux man page

## Name

array_cate - append subset of one array to another array

## Syntax

**#include <array.h>**

void **array_cate** (array* *x* ,array* *y* , int64 *pos* ,int64 *stop* );

array *x* ;  
array *y* ;  
int64 *pos* ;  
int64 *stop* ;  
array_cate(& *x* , *y* , *pos* , *stop* );

## Description

array_cate is like array_cat, but uses only byte positions *pos* through *stop* -1 in *y* . It fails if *pos* negative, or if *stop* is smaller than *pos* , or if the number of initialized bytes in *y* is smaller than *stop* .

## See Also

***[array_allocate](https://linux.die.net/man/3/array_allocate)** (3)* , ***[array_get](https://linux.die.net/man/3/array_get)** (3)* , ***[array_fail](https://linux.die.net/man/3/array_fail)** (3)* , ***[array_reset](https://linux.die.net/man/3/array_reset)** (3)* , ***[array_cat](https://linux.die.net/man/3/array_cat)** (3)* , ***[array_cats](https://linux.die.net/man/3/array_cats)** (3)* , ***[array_cats0](https://linux.die.net/man/3/array_cats0)** (3)* , ***array_cate** (3)*

## Referenced By

**[array_cat0](https://linux.die.net/man/3/array_cat0)** (3), **[array_catb](https://linux.die.net/man/3/array_catb)** (3)