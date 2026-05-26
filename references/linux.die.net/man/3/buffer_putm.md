---
title: "buffer_putm(3): ASCIIZ string to buffer - Linux man page"
source: "https://linux.die.net/man/3/buffer_putm"
---

# buffer_putm(3) - Linux man page

## Name

buffer_putm - write ASCIIZ **string** (s) to buffer

## Syntax

**#include <buffer.h>**

int **buffer_putm** (buffer* *b* ,const char* *x* ,...);

## Description

buffer_putm is like buffer_puts, but it can be passed more than one string.

## Return Value

buffer_putm returns 0 if everything was fine, -1 on error (setting errno).

## See Also

***[buffer_putsalign](https://linux.die.net/man/3/buffer_putsalign)** (3)* , ***[buffer_put](https://linux.die.net/man/3/buffer_put)** (3)* , ***[buffer_flush](https://linux.die.net/man/3/buffer_flush)** (3)* , ***[buffer](https://linux.die.net/man/3/buffer)** (3)*