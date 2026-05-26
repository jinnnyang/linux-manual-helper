---
title: "stralloc_copys(3): copy data into stralloc - Linux man page"
source: "https://linux.die.net/man/3/stralloc_copys"
---

# stralloc_copys(3) - Linux man page

## Name

stralloc_copys - copy data into a stralloc

## Syntax

**#include <stralloc.h>**

int **stralloc_copys** (stralloc* *sa* ,const char* *buf* );

## Description

stralloc_copys copies a \0-terminated string from *buf* into *sa* , without the \0. It is the same as **stralloc_copyb** (& *sa* , *buf* , str_len( *buf* )).

The data that *sa* previously contained is overwritten and truncated.

If stralloc_copys runs out of memory, stralloc_copys leaves *sa* alone and return 0, otherwise it returns 1.

## Return Value

1 for success, 0 on memory allocation failure.

## See Also

***[stralloc_copyb](https://linux.die.net/man/3/stralloc_copyb)** (3)*

## Referenced By

**[stralloc_copym](https://linux.die.net/man/3/stralloc_copym)** (3), **[stralloc_init](https://linux.die.net/man/3/stralloc_init)** (3), **[stralloc_zero](https://linux.die.net/man/3/stralloc_zero)** (3)