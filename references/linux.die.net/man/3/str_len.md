---
title: "str_len(3): find length of ASCIIZ string - Linux man page"
source: "https://linux.die.net/man/3/str_len"
---

# str_len(3) - Linux man page

## Name

str_len - find length of ASCIIZ string

## Syntax

**#include <str.h>**

size_t **str_len** (const char* *string* );

## Description

str_len returns the index of the first occurrance of \0 in *string* .

## See Also

***[strlen](https://linux.die.net/man/3/strlen)** (3)*