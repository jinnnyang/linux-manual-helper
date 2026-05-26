---
title: buffer_seek(3) - Linux man page
source: "https://linux.die.net/man/3/buffer_seek"
---

# buffer_seek(3) - Linux man page

## Name

buffer_seek - remove bytes from beginning of string in buffer

## Syntax

**#include <buffer.h>**

void **buffer_seek** (buffer* *b* ,size_t *r* );

## Description

buffer_seek removes *r* bytes from the beginning of the string. *r* must be at most the current length of the string.

## See Also

***[buffer_init](https://linux.die.net/man/3/buffer_init)** (3)* , ***[buffer_feed](https://linux.die.net/man/3/buffer_feed)** (3)* , ***[buffer_peek](https://linux.die.net/man/3/buffer_peek)** (3)* , ***[buffer_get](https://linux.die.net/man/3/buffer_get)** (3)* , ***[buffer](https://linux.die.net/man/3/buffer)** (3)*

## Referenced By

**[buffer_get_token](https://linux.die.net/man/3/buffer_get_token)** (3), **[buffer_get_token_pred](https://linux.die.net/man/3/buffer_get_token_pred)** (3), **[buffer_getline](https://linux.die.net/man/3/buffer_getline)** (3)