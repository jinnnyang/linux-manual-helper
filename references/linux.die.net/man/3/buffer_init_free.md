---
title: buffer_init_free(3) - Linux man page
source: "https://linux.die.net/man/3/buffer_init_free"
---

# buffer_init_free(3) - Linux man page

## Name

buffer_init_free - initialize buffer structure

## Syntax

**#include <buffer.h>**

void **buffer_init_free** (buffer & *b* , ssize_t (* *op* )(int,char*,size_t),  
int *fd* , char* *y* , size_t *ylen* );

## Description

buffer_init_free is like buffer_init except that the memory ( *y* is marked to be freed by buffer_close().

## See Also

***[buffer_init](https://linux.die.net/man/3/buffer_init)** (3)* , ***buffer_mmap_read** (3)* , ***[buffer](https://linux.die.net/man/3/buffer)** (3)*

## Referenced By

**[buffer_close](https://linux.die.net/man/3/buffer_close)** (3)