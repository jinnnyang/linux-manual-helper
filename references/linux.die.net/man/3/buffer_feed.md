---
title: buffer_feed(3) - Linux man page
source: "https://linux.die.net/man/3/buffer_feed"
---

# buffer_feed(3) - Linux man page

## Name

buffer_feed - low-level component of buffer_get

## Syntax

**#include <buffer.h>**

int **buffer_feed** (buffer* *b* );

## Description

If the string is nonempty, buffer_feed returns the length of the string. If the string is empty, buffer_feed uses the read operation to feed data into the string; it then returns the new length of the string, or 0 for end of input, or -1 for error.

## See Also

***[buffer_init](https://linux.die.net/man/3/buffer_init)** (3)* , ***[buffer_get](https://linux.die.net/man/3/buffer_get)** (3)* , ***[buffer_peek](https://linux.die.net/man/3/buffer_peek)** (3)* , ***buffer_feed** (3)* , ***[buffer](https://linux.die.net/man/3/buffer)** (3)*

## Referenced By

**[buffer_get_token](https://linux.die.net/man/3/buffer_get_token)** (3), **[buffer_get_token_pred](https://linux.die.net/man/3/buffer_get_token_pred)** (3), **[buffer_getline](https://linux.die.net/man/3/buffer_getline)** (3), **[buffer_seek](https://linux.die.net/man/3/buffer_seek)** (3)