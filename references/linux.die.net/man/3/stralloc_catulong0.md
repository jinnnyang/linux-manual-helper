---
title: stralloc_catulong0(3) - Linux man page
source: "https://linux.die.net/man/3/stralloc_catulong0"
---

# stralloc_catulong0(3) - Linux man page

## Name

stralloc_catulong0 - append an integer to a stralloc

## Syntax

**#include <stralloc.h>**

int **stralloc_catulong0** (stralloc* *sa* , unsigned long int *in* , size_t *n* );

## Description

stralloc_catulong0 converts in to a string using **fmt_ulong0** and appends the result to *sa* , allocating memory as necessary.

If there was a memory allocation failure, stralloc_catulong0 returns 0, else 1.

## Return Value

1 for success, 0 on memory allocation failure.

## See Also

***[fmt_ulong0](https://linux.die.net/man/3/fmt_ulong0)** (3)*