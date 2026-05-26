---
title: "byte_equal(3): compare two strings - Linux man page"
source: "https://linux.die.net/man/3/byte_equal"
---

# byte_equal(3) - Linux man page

## Name

byte_equal - compare two strings

## Syntax

**#include <byte.h>**

int **byte_equal** (const char * *one* ,size_t *len* ,const char * *two* );

## Description

*byte_equal* returns 1 if the strings are equal, 0 otherwise.

When the strings are different, byte_equal does not read bytes past the first difference.

## See Also

***[byte_diff](https://linux.die.net/man/3/byte_diff)** (3)*