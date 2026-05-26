---
title: "buffer_close(3): close buffer - Linux man page"
source: "https://linux.die.net/man/3/buffer_close"
---

# buffer_close(3) - Linux man page

## Name

buffer_close - close buffer

## Syntax

**#include <buffer.h>**

void **buffer_close** (buffer* *b* );

## Description

buffer_close close the file associated with the buffer and frees/unmaps the memory associated with the buffer if buffer_init_free or buffer_mmapread were used.

## See Also

***[buffer_init](https://linux.die.net/man/3/buffer_init)** (3)* , ***[buffer_init_free](https://linux.die.net/man/3/buffer_init_free)** (3)* , ***[buffer_mmapread](https://linux.die.net/man/3/buffer_mmapread)** (3)*