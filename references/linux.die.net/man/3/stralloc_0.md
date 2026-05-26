---
title: "stralloc_0(3): append \0 to stralloc - Linux man page"
source: "https://linux.die.net/man/3/stralloc_0"
---

# stralloc_0(3) - Linux man page

## Name

stralloc_0 - append \0 to a stralloc

## Syntax

**#include <stralloc.h>**

int **stralloc_0** (stralloc* *sa* );

## Description

stralloc_0 appends \0 to a stralloc.

It is a shortcut for stralloc_append( *sa* ,"").

## Return Value

1 for success, 0 on memory allocation failure.

## See Also

***[stralloc_append](https://linux.die.net/man/3/stralloc_append)** (3)*