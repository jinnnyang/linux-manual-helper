---
title: "str_start(3): compare prefixes of strings - Linux man page"
source: "https://linux.die.net/man/3/str_start"
---

# str_start(3) - Linux man page

## Name

str_start - compare prefixes of strings

## Syntax

**#include <str.h>**

size_t **str_start** (const char* *a* ,const char* *b* );

## Description

str_start returns 1 if *b* is a prefix of *a* , 0 otherwise.

## See Also

***[strncmp](https://linux.die.net/man/3/strncmp)** (3)*

## Referenced By

**[case_starts](https://linux.die.net/man/3/case_starts)** (3)