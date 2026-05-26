---
title: stralloc_diffs(3) - Linux man page
source: "https://linux.die.net/man/3/stralloc_diffs"
---

# stralloc_diffs(3) - Linux man page

## Name

stralloc_diffs - check if string is prefix of stralloc

## Syntax

**#include <stralloc.h>**

int **stralloc_diffs** (stralloc* *a* ,const char* *b* );

## Description

stralloc_diffs returns negative, 0, or positive, depending on whether the \0-terminated string in *a* , without the terminating \0, is lexicographically smaller than, equal to, or greater than the string stored in *a* .

## Return Value

<0 if a<b, 0 if a==b, >0 if a>b.

## See Also

***[stralloc_diff](https://linux.die.net/man/3/stralloc_diff)** (3)* , ***[stralloc_starts](https://linux.die.net/man/3/stralloc_starts)** (3)* , ***[str_diff](https://linux.die.net/man/3/str_diff)** (3)*