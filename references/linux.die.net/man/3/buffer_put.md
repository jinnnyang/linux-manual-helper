---
title: "buffer_put(3): binary data to buffer - Linux man page"
source: "https://linux.die.net/man/3/buffer_put"
---

# buffer_put(3) - Linux man page

## Name

buffer_put - write binary data to buffer

## Syntax

**#include <buffer.h>**

int **buffer_put** (buffer* *b* ,const char* *x* ,size_t *len* );

## Description

buffer_put writes *len* bytes from *x* to *b* .

The difference to buffer_putalign is that, when there isn't enough space for new data, buffer_put calls buffer_flush before copying any data, while buffer_putalign fills all available space with data before calling buffer_flush.

## Return Value

buffer_put returns 0 if everything was fine, -1 on error (setting errno).

## See Also

***[buffer_putalign](https://linux.die.net/man/3/buffer_putalign)** (3)* , ***[buffer_puts](https://linux.die.net/man/3/buffer_puts)** (3)* , ***[buffer_flush](https://linux.die.net/man/3/buffer_flush)** (3)* , ***[buffer](https://linux.die.net/man/3/buffer)** (3)*

## Referenced By

**[buffer_put8long](https://linux.die.net/man/3/buffer_put8long)** (3), **[buffer_puterror](https://linux.die.net/man/3/buffer_puterror)** (3), **[buffer_puterror2](https://linux.die.net/man/3/buffer_puterror2)** (3), **[buffer_putflush](https://linux.die.net/man/3/buffer_putflush)** (3), **[buffer_putlong](https://linux.die.net/man/3/buffer_putlong)** (3), **[buffer_putlonglong](https://linux.die.net/man/3/buffer_putlonglong)** (3), **[buffer_putm](https://linux.die.net/man/3/buffer_putm)** (3), **[buffer_putnlflush](https://linux.die.net/man/3/buffer_putnlflush)** (3), **[buffer_putsalign](https://linux.die.net/man/3/buffer_putsalign)** (3), **[buffer_putsflush](https://linux.die.net/man/3/buffer_putsflush)** (3), **[buffer_putspace](https://linux.die.net/man/3/buffer_putspace)** (3), **[buffer_putulong](https://linux.die.net/man/3/buffer_putulong)** (3), **[buffer_putulonglong](https://linux.die.net/man/3/buffer_putulonglong)** (3), **[buffer_putxlong](https://linux.die.net/man/3/buffer_putxlong)** (3)