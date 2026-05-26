---
title: "byte_diff(3): compare two strings - Linux man page"
source: "https://linux.die.net/man/3/byte_diff"
---

# byte_diff(3) - Linux man page

## Name

byte_diff - compare two strings

## Syntax

**#include <byte.h>**

int **byte_diff** (const char * *one* ,size_t *len* ,const char * *two* );

## Description

*byte_diff* returns negative, 0, or positive, depending on whether the string *one* [0], *one* [1], ..., *one* [ *len* -1] is lexicographically smaller than, equal to, or greater than the string *one* [0], *one* [1], ..., *one* [ *len* -1].

When the strings are different, byte_diff does not read bytes past the first difference.

## See Also

***[byte_equal](https://linux.die.net/man/3/byte_equal)** (3)*

## Referenced By

**[case_diffb](https://linux.die.net/man/3/case_diffb)** (3)