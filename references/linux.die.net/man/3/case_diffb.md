---
title: case_diffb(3) - Linux man page
source: "https://linux.die.net/man/3/case_diffb"
---

# case_diffb(3) - Linux man page

## Name

case_diffb - compare strings case-insensitively

## Syntax

**#include <case.h>**

int **case_diffb** (const void* *a* ,size_t *len* ,const void* *b* );

## Description

case_diffb is similar to byte_diff. The difference is that for the comparison 'A' == 'a', 'B' == 'b', ..., 'Z' == 'z'.

## See Also

***[byte_diff](https://linux.die.net/man/3/byte_diff)** (3)*