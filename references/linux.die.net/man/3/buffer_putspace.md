---
title: "buffer_putspace(3): ASCII space to buffer - Linux man page"
source: "https://linux.die.net/man/3/buffer_putspace"
---

# buffer_putspace(3) - Linux man page

## Name

buffer_putspace - write ASCII space to buffer

## Syntax

**#include <buffer.h>**

int **buffer_putspace** (buffer* *b* );

## Description

buffer_putspace writes a single ASCII space character to *b* .

## Return Value

0 if everything is fine, -1 on error (setting *errno* ).

## See Also

***[buffer_puts](https://linux.die.net/man/3/buffer_puts)** (3)* , ***[buffer_put](https://linux.die.net/man/3/buffer_put)** (3)* , ***[buffer_flush](https://linux.die.net/man/3/buffer_flush)** (3)* , ***[buffer](https://linux.die.net/man/3/buffer)** (3)*