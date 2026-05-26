---
title: buffer_putulonglong(3) - Linux man page
source: "https://linux.die.net/man/3/buffer_putulonglong"
---

# buffer_putulonglong(3) - Linux man page

## Name

buffer_putulonglong - write a decimal ASCII representation of a signed long integer to buffer

## Syntax

**#include <buffer.h>**

int **buffer_putulonglong** (buffer* *b* ,unsigned long long *x* );

## Description

buffer_putulonglong is equivalent to passing the result of fmt_ulonglong to buffer_put.

## Return Value

0 if everything is fine, -1 on error (setting *errno* ).

## See Also

***[fmt_ulonglong](https://linux.die.net/man/3/fmt_ulonglong)** (3)* , ***[buffer_put](https://linux.die.net/man/3/buffer_put)** (3)* , ***[buffer_flush](https://linux.die.net/man/3/buffer_flush)** (3)* , ***[buffer](https://linux.die.net/man/3/buffer)** (3)*