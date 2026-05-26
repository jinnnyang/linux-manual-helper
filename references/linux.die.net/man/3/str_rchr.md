---
title: "str_rchr(3): find char in ASCIIZ string - Linux man page"
source: "https://linux.die.net/man/3/str_rchr"
---

# str_rchr(3) - Linux man page

## Name

str_rchr - find character in ASCIIZ string

## Syntax

**#include <str.h>**

size_t **str_rchr** (const char* *haystack* ,char *needle* );

## Description

str_rchr returns the index of the last occurrance of needle or the first occurrance of \0 in *string* .

## See Also

***[strchr](https://linux.die.net/man/3/strchr)** (3)*