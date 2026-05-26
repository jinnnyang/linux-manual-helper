---
title: buffer_putlonglong(3) - Linux man page
source: "https://linux.die.net/man/3/buffer_putlonglong"
---

# buffer_putlonglong(3) - Linux man page

## Name

buffer_putlonglong - write a decimal ASCII representation of a signed long integer to buffer

## Syntax

**#include <buffer.h>**

int **buffer_putlonglong** (buffer* *b* ,signed long long *x* );

## Description

buffer_putlonglong is equivalent to passing the result of fmt_longlong to buffer_put.

## Return Value

0 if everything is fine, -1 on error (setting *errno* ).

## See Also

***[fmt_longlong](https://linux.die.net/man/3/fmt_longlong)** (3)* , ***[buffer_put](https://linux.die.net/man/3/buffer_put)** (3)* , ***[buffer_flush](https://linux.die.net/man/3/buffer_flush)** (3)* , ***[buffer](https://linux.die.net/man/3/buffer)** (3)*