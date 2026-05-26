---
title: "stralloc_copym(3): copy string to stralloc - Linux man page"
source: "https://linux.die.net/man/3/stralloc_copym"
---

# stralloc_copym(3) - Linux man page

## Name

stralloc_copym - copy **string** (s) to a stralloc

## Syntax

**#include <stralloc.h>**

int **stralloc_copym** (stralloc* *sa* ,const char* *s* , ...);

## Description

stralloc_cats copies \0-terminated strings from *s* ... to *sa* , allocating space if necessary, and returns 1. If there is data in the *sa* , it is cleared first.

If it runs out of memory, stralloc_copym returns 0. At that point, it may already have copied a few of the strings to sa.

## Return Value

1 for success, 0 on memory allocation failure.

## See Also

***[stralloc_copys](https://linux.die.net/man/3/stralloc_copys)** (3)*

## Referenced By

**[stralloc_catm](https://linux.die.net/man/3/stralloc_catm)** (3)