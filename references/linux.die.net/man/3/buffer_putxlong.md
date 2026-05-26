---
title: buffer_putxlong(3) - Linux man page
source: "https://linux.die.net/man/3/buffer_putxlong"
---

# buffer_putxlong(3) - Linux man page

## Name

buffer_putxlong - write a hexidecimal ASCII representation of an unsigned long integer to buffer

## Syntax

**#include <buffer.h>**

int **buffer_putxlong** (buffer* *b* ,unsigned long *x* );

## Description

buffer_putxlong is similar to passing the result of fmt_xlong to buffer_put.

## Return Value

0 if everything is fine, -1 on error (setting *errno* ).

## See Also

***[fmt_xlong](https://linux.die.net/man/3/fmt_xlong)** (3)* , ***[buffer_put](https://linux.die.net/man/3/buffer_put)** (3)* , ***[buffer_flush](https://linux.die.net/man/3/buffer_flush)** (3)* , ***[buffer](https://linux.die.net/man/3/buffer)** (3)*