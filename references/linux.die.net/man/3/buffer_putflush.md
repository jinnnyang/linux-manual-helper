---
title: "buffer_putflush(3): binary data to buffer/flush - Linux man page"
source: "https://linux.die.net/man/3/buffer_putflush"
---

# buffer_putflush(3) - Linux man page

## Name

buffer_putflush - write binary data to buffer and flush

## Syntax

**#include <buffer.h>**

int **buffer_putflush** (buffer* *b* , const char* *x* ,size_t *len* );

## Description

buffer_putflush is similar to calling buffer_put( *b* , *x* , *len* ) and then buffer_flush( *b* ).

## Return Value

0 if everything is fine, -1 on error (setting *errno* ).

## See Also

***[buffer_put](https://linux.die.net/man/3/buffer_put)** (3)* , ***[buffer_flush](https://linux.die.net/man/3/buffer_flush)** (3)* , ***[buffer](https://linux.die.net/man/3/buffer)** (3)*