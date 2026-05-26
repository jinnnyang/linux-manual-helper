---
title: "str_equal(3): compare two ASCIIZ strings - Linux man page"
source: "https://linux.die.net/man/3/str_equal"
---

# str_equal(3) - Linux man page

## Name

str_equal - compare two ASCIIZ strings

## Syntax

**#include <str.h>**

size_t **str_equal** (const char* *a* ,const char* *b* );

## Description

**str_equal** returns nonzero if *a* and *b* match up to and including the first occurrance of \0.

If the strings are different, str_equal does not read bytes past the first difference.

## See Also

***[strlen](https://linux.die.net/man/3/strlen)** (3)*