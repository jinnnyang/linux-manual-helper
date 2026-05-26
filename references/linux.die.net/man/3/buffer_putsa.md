---
title: "buffer_putsa(3): stralloc to buffer - Linux man page"
source: "https://linux.die.net/man/3/buffer_putsa"
---

# buffer_putsa(3) - Linux man page

## Name

buffer_putsa - write stralloc to buffer

## Syntax

```
#include <stralloc.h>
#include <buffer.h>

 int  buffer_putsa (buffer*  b ,const char*  x );
```

## Description

buffer_putsa is equivalent to buffer_put(b,x.sa,x.len).

## Return Value

0 if everything is fine, -1 on error (setting *errno* ).

## See Also

**[buffer_puts](https://linux.die.net/man/3/buffer_puts)** (3), **[buffer_flush](https://linux.die.net/man/3/buffer_flush)** (3), **[buffer](https://linux.die.net/man/3/buffer)** (3)