---
title: "buffer_putsaflush(3): stralloc to buffer/flush - Linux man page"
source: "https://linux.die.net/man/3/buffer_putsaflush"
---

# buffer_putsaflush(3) - Linux man page

## Name

buffer_putsa - write stralloc to buffer and flush

## Syntax

```
#include <stralloc.h>
#include <buffer.h>

 int  buffer_putsaflush (buffer*  b ,const char*  x );
```

## Description

buffer_putsaflush is equivalent to buffer_putflush(b,x.sa,x.len).

## Return Value

0 if everything is fine, -1 on error (setting *errno* ).

## See Also

**[buffer_puts](https://linux.die.net/man/3/buffer_puts)** (3), **[buffer_flush](https://linux.die.net/man/3/buffer_flush)** (3), **[buffer](https://linux.die.net/man/3/buffer)** (3)