---
title: "str_chr(3): find char in ASCIIZ string - Linux man page"
source: "https://linux.die.net/man/3/str_chr"
---

# str_chr(3) - Linux man page

## Name

str_chr - find character in ASCIIZ string

## Syntax

**#include <str.h>**

size_t **str_chr** (const char* *haystack* ,char *needle* );

## Description

str_chr returns the index of the first occurrance of *needle* or \0 in *string* .

## See Also

***[strchr](https://linux.die.net/man/3/strchr)** (3)*