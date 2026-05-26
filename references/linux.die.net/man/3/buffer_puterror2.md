---
title: buffer_puterror2(3) - Linux man page
source: "https://linux.die.net/man/3/buffer_puterror2"
---

# buffer_puterror2(3) - Linux man page

## Name

buffer_puterror2 - write error string to buffer and flush

## Syntax

**#include <buffer.h>**

int **buffer_puterror2** (buffer* *b* ,int *errnum* );

## Description

buffer_puterror2 writes the error message corresponding to the error number in *errnum* to the buffer (e.g. "No such file or directory" for ENOENT).

## Return Value

0 if everything is fine, -1 on error (setting *errno* ).

## See Also

***[buffer_puterror](https://linux.die.net/man/3/buffer_puterror)** (3)* , ***[buffer_puts](https://linux.die.net/man/3/buffer_puts)** (3)* , ***[buffer_put](https://linux.die.net/man/3/buffer_put)** (3)* , ***[buffer_flush](https://linux.die.net/man/3/buffer_flush)** (3)* , ***[buffer](https://linux.die.net/man/3/buffer)** (3)*