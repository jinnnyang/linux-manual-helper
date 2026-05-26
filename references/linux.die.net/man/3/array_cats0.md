---
title: "array_cats0(3): append C string to array - Linux man page"
source: "https://linux.die.net/man/3/array_cats0"
---

# array_cats0(3) - Linux man page

## Name

array_cats0 - append C string to an array

## Syntax

**#include <array.h>**

void **array_cats0** (array* *x* ,const char* *y* );

array *x* ;  
array_cats0(& *x* ,"fnord");

## Description

array_cats0 appends the contents of the 0-terminated string *y* , including the terminating 0 byte, to the array *x* .

array_cats0 handles failure in the same way as array_cat.

## See Also

***[array_allocate](https://linux.die.net/man/3/array_allocate)** (3)* , ***[array_get](https://linux.die.net/man/3/array_get)** (3)* , ***[array_fail](https://linux.die.net/man/3/array_fail)** (3)* , ***[array_reset](https://linux.die.net/man/3/array_reset)** (3)* , ***[array_cat](https://linux.die.net/man/3/array_cat)** (3)* , ***[array_catb](https://linux.die.net/man/3/array_catb)** (3)* , ***[array_cats](https://linux.die.net/man/3/array_cats)** (3)* , ***[array_cate](https://linux.die.net/man/3/array_cate)** (3)*

## Referenced By

**[array_cat0](https://linux.die.net/man/3/array_cat0)** (3)