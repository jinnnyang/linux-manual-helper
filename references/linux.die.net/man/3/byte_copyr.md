---
title: "byte_copyr(3): copy string - Linux man page"
source: "https://linux.die.net/man/3/byte_copyr"
---

# byte_copyr(3) - Linux man page

## Name

byte_copyr - copy a string

## Syntax

**#include <byte.h>**

void **byte_copyr** (char * *out* ,size_t *len* ,const char * *in* );

## Description

*byte_copyr* copies *in* [ *len* -1] to *out* [ *len* -1], *in* [ *len* -2] to *out* [ *len* -2], etc., and *in* [0] to *out* [0].

## See Also

***[byte_copy](https://linux.die.net/man/3/byte_copy)** (3)*

## Referenced By

**[byte_zero](https://linux.die.net/man/3/byte_zero)** (3)