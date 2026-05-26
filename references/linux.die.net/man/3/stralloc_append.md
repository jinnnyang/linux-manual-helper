---
title: "stralloc_append(3): append char to stralloc - Linux man page"
source: "https://linux.die.net/man/3/stralloc_append"
---

# stralloc_append(3) - Linux man page

## Name

stralloc_append - append a character to a stralloc

## Syntax

**#include <stralloc.h>**

int **stralloc_append** (stralloc* *sa* ,const char* *in* );

## Description

stralloc_append appends the byte from * *buf* to the string stored in *sa* , allocating space if necessary, and returns 1.

If it runs out of memory, stralloc_append leaves *sa* alone and returns 0.

## Return Value

1 for success, 0 on memory allocation failure.

## See Also

***[stralloc_copyb](https://linux.die.net/man/3/stralloc_copyb)** (3)*

## Referenced By

**[stralloc_0](https://linux.die.net/man/3/stralloc_0)** (3)