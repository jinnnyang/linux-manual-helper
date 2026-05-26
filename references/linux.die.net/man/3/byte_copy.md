---
title: "byte_copy(3): copy string - Linux man page"
source: "https://linux.die.net/man/3/byte_copy"
---

# byte_copy(3) - Linux man page

## Name

byte_copy - copy a string

## Syntax

**#include <byte.h>**

void **byte_copy** (char * *out* ,size_t *len* ,const char * *in* );

## Description

*byte_copy* copies *in* [0] to *out* [0], *in* [1] to *out* [1], etc., and finally *in* [ *len* -1] to *out* [ *len* -1].

## See Also

***[byte_copyr](https://linux.die.net/man/3/byte_copyr)** (3)*

## Referenced By

**[byte_zero](https://linux.die.net/man/3/byte_zero)** (3)