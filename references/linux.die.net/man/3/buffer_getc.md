---
title: "buffer_getc(3): read one char from buffer - Linux man page"
source: "https://linux.die.net/man/3/buffer_getc"
---

# buffer_getc(3) - Linux man page

## Name

buffer_getc - read one char from buffer

## Syntax

**#include <buffer.h>**

int **buffer_getc** (buffer* *b* ,char* *x* );

## Description

buffer_getc(b,x) is similar to buffer_get(b,x,1).

## See Also

***[buffer_init](https://linux.die.net/man/3/buffer_init)** (3)* , ***[buffer_get](https://linux.die.net/man/3/buffer_get)** (3)* , ***[buffer](https://linux.die.net/man/3/buffer)** (3)*