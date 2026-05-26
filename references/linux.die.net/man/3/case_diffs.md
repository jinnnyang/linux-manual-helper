---
title: case_diffs(3) - Linux man page
source: "https://linux.die.net/man/3/case_diffs"
---

# case_diffs(3) - Linux man page

## Name

case_diffs - compare strings case-insensitively

## Syntax

**#include <case.h>**

int **case_diffs** (const char* *a* ,const char* *b* );

## Description

case_diffs is similar to str_diff. The difference is that for the comparison 'A' == 'a', 'B' == 'b', ..., 'Z' == 'z'.

## See Also

***[str_diff](https://linux.die.net/man/3/str_diff)** (3)*