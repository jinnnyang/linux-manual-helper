---
title: buffer_putsflush(3) - Linux man page
source: "https://linux.die.net/man/3/buffer_putsflush"
---

# buffer_putsflush(3) - Linux man page

## Name

buffer_putsflush - write ASCIIZ string to buffer and flush

## Syntax

**#include <buffer.h>**

int **buffer_putsflush** (buffer* *b* ,const char* *x* );

## Description

buffer_putsflush is like buffer_putflush with *len* determined as the number of bytes before the first \0 in *x* .

## See Also

***[buffer_put](https://linux.die.net/man/3/buffer_put)** (3)* , ***[buffer_flush](https://linux.die.net/man/3/buffer_flush)** (3)* , ***[buffer](https://linux.die.net/man/3/buffer)** (3)*