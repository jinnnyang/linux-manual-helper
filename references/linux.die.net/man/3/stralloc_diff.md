---
title: "stralloc_diff(3): compare two strallocs - Linux man page"
source: "https://linux.die.net/man/3/stralloc_diff"
---

# stralloc_diff(3) - Linux man page

## Name

stralloc_diffs - compare two strallocs

## Syntax

**#include <stralloc.h>**

int **stralloc_diff** (const stralloc* *a* ,const stralloc* *b* );

## Description

stralloc_diff returns negative, 0, or positive, depending on whether *a* is lexicographically smaller than, equal to, or greater than the string *b* .

## Return Value

<0 if a<b, 0 if a==b, >0 if a>b.

## See Also

***[stralloc_diffs](https://linux.die.net/man/3/stralloc_diffs)** (3)* , ***[stralloc_starts](https://linux.die.net/man/3/stralloc_starts)** (3)*