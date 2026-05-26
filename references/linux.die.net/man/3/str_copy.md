---
title: "str_copy(3): copy ASCIIZ string - Linux man page"
source: "https://linux.die.net/man/3/str_copy"
---

# str_copy(3) - Linux man page

## Name

str_copy - copy an ASCIIZ string

## Syntax

**#include <str.h>**

size_t **str_copy** (char* *out* ,const char* *in* );

## Description

str_copy copies the leading bytes of *in* to *out* up to and including the first occurrance of \0.

str_copy returns the number of bytes copied.

## See Also

***[strlen](https://linux.die.net/man/3/strlen)** (3)*