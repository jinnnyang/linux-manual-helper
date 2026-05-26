---
title: "stralloc_copy(3): copy data into stralloc - Linux man page"
source: "https://linux.die.net/man/3/stralloc_copy"
---

# stralloc_copy(3) - Linux man page

## Name

stralloc_copy - copy data into a stralloc

## Syntax

**#include <stralloc.h>**

int **stralloc_copy** (stralloc* *sato* ,stralloc* *safrom* );

## Description

stralloc_copy copies the string stored in *safrom* into *sa* . It is the same as **stralloc_copyb** (& *sato* , *safrom* .s, *safrom* .len). *safrom* must already be allocated.

The data that *sa* previously contained is overwritten and truncated.

If stralloc_copy has trouble allocating memory, it returns 0. Otherwise it returns 1.

## Return Value

1 for success, 0 on memory allocation failure.

## See Also

***[stralloc_copyb](https://linux.die.net/man/3/stralloc_copyb)** (3)*