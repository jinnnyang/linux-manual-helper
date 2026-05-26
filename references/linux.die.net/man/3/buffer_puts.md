---
title: "buffer_puts(3): ASCIIZ string to buffer - Linux man page"
source: "https://linux.die.net/man/3/buffer_puts"
---

# buffer_puts(3) - Linux man page

## Name

buffer_puts - write ASCIIZ string to buffer

## Syntax

**#include <buffer.h>**

int **buffer_puts** (buffer* *b* ,const char* *x* );

## Description

buffer_puts is like buffer_put with *len* determined as the number of bytes before the first \0 in *x* .

The difference to buffer_putsalign is that, when there isn't enough space for new data, buffer_puts calls buffer_flush before copying any data, while buffer_putsalign fills all available space with data before calling buffer_flush.

## Return Value

buffer_puts returns 0 if everything was fine, -1 on error (setting errno).

## See Also

***[buffer_putsalign](https://linux.die.net/man/3/buffer_putsalign)** (3)* , ***[buffer_put](https://linux.die.net/man/3/buffer_put)** (3)* , ***[buffer_flush](https://linux.die.net/man/3/buffer_flush)** (3)* , ***[buffer](https://linux.die.net/man/3/buffer)** (3)*

## Referenced By

**[buffer_puterror](https://linux.die.net/man/3/buffer_puterror)** (3), **[buffer_puterror2](https://linux.die.net/man/3/buffer_puterror2)** (3), **[buffer_putnlflush](https://linux.die.net/man/3/buffer_putnlflush)** (3), **[buffer_putsa](https://linux.die.net/man/3/buffer_putsa)** (3), **[buffer_putsaflush](https://linux.die.net/man/3/buffer_putsaflush)** (3), **[buffer_putspace](https://linux.die.net/man/3/buffer_putspace)** (3)