---
title: buffer_putulong(3) - Linux man page
source: "https://linux.die.net/man/3/buffer_putulong"
---

# buffer_putulong(3) - Linux man page

## Name

buffer_putulong - write a decimal ASCII representation of an unsigned long integer to buffer

## Syntax

**#include <buffer.h>**

int **buffer_putulong** (buffer* *b* ,unsigned long *x* );

## Description

buffer_putulong is similar to passing the result of fmt_ulong to buffer_put.

## Return Value

0 if everything is fine, -1 on error (setting *errno* ).

## See Also

***[fmt_ulong](https://linux.die.net/man/3/fmt_ulong)** (3)* , ***[buffer_put](https://linux.die.net/man/3/buffer_put)** (3)* , ***[buffer_flush](https://linux.die.net/man/3/buffer_flush)** (3)* , ***[buffer](https://linux.die.net/man/3/buffer)** (3)*