---
title: "str_diff(3): compare two ASCIIZ strings - Linux man page"
source: "https://linux.die.net/man/3/str_diff"
---

# str_diff(3) - Linux man page

## Name

str_diff - compare two ASCIIZ strings

## Syntax

**#include <str.h>**

int **str_diff** (const char* *a* ,const char* *b* );

## Description

**str_diff** returns negative, 0, or positive, depending on whether the string *a* [0], *a* [1], ..., *a* [n]=='\0' is lexicographically smaller than, equal to, or greater than the string *b* [0], *b* [1], ..., *b* [m-1]=='\0'.

If the strings are different, str_diff does not read bytes past the first difference.

## See Also

***[strlen](https://linux.die.net/man/3/strlen)** (3)*

## Referenced By

**[case_diffs](https://linux.die.net/man/3/case_diffs)** (3), **[stralloc_diffs](https://linux.die.net/man/3/stralloc_diffs)** (3)