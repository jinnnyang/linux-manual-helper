---
title: buffer_put8long(3) - Linux man page
source: "https://linux.die.net/man/3/buffer_put8long"
---

# buffer_put8long(3) - Linux man page

## Name

buffer_put8long - write an octal ASCII representation of an unsigned long integer to buffer

## Syntax

**#include <buffer.h>**

int **buffer_put8long** (buffer* *b* ,unsigned long *x* );

## Description

buffer_put8long is similar to passing the result of fmt_8long to buffer_put.

## Return Value

0 if everything is fine, -1 on error (setting *errno* ).

## See Also

***[fmt_8long](https://linux.die.net/man/3/fmt_8long)** (3)* , ***[buffer_put](https://linux.die.net/man/3/buffer_put)** (3)* , ***[buffer_flush](https://linux.die.net/man/3/buffer_flush)** (3)* , ***[buffer](https://linux.die.net/man/3/buffer)** (3)*