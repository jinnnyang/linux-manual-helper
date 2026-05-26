---
title: buffer_putlong(3) - Linux man page
source: "https://linux.die.net/man/3/buffer_putlong"
---

# buffer_putlong(3) - Linux man page

## Name

buffer_putlong - write a decimal ASCII representation of a signed long integer to buffer

## Syntax

**#include <buffer.h>**

int **buffer_putlong** (buffer* *b* ,signed long *x* );

## Description

buffer_putlong is similar to passing the result of fmt_long to buffer_put.

## Return Value

0 if everything is fine, -1 on error (setting *errno* ).

## See Also

***[fmt_long](https://linux.die.net/man/3/fmt_long)** (3)* , ***[buffer_put](https://linux.die.net/man/3/buffer_put)** (3)* , ***[buffer_flush](https://linux.die.net/man/3/buffer_flush)** (3)* , ***[buffer](https://linux.die.net/man/3/buffer)** (3)*