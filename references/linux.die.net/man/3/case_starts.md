---
title: case_starts(3) - Linux man page
source: "https://linux.die.net/man/3/case_starts"
---

# case_starts(3) - Linux man page

## Name

case_starts - compare prefixes of strings case-insensitively

## Syntax

**#include <case.h>**

int **case_starts** (const char* *a* ,const char* *b* );

## Description

case_starts returns 1 if *b* is a prefix of *a* , 0 otherwise. For this comparison, 'A' == 'a', 'B' == 'b', ..., 'Z' == 'z'.

## See Also

***[str_start](https://linux.die.net/man/3/str_start)** (3)*