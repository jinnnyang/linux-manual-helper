---
title: "byte_chr(3): search for byte in string - Linux man page"
source: "https://linux.die.net/man/3/byte_chr"
---

# byte_chr(3) - Linux man page

## Name

byte_chr - search for a byte in a string

## Syntax

**#include <byte.h>**

size_t **byte_chr** (const char * *haystack* ,size_t *len* ,char *needle* );

## Description

*byte_chr* returns the smallest integer *i* between 0 and *len* -1 inclusive such that *one* [ *i* ] equals *needle* .

If no such integer exists, byte_chr returns *len* .

byte_chr may read all bytes *one* [0], *one* [1], ..., *one* [ *len* -1], even if not all the bytes are relevant to the answer.

## See Also

***[byte_rchr](https://linux.die.net/man/3/byte_rchr)** (3)*