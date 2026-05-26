---
title: "memset(3): fill memory with constant byte - Linux man page"
source: "https://linux.die.net/man/3/memset"
---

# memset(3) - Linux man page

## Name

memset - fill memory with a constant byte

## Synopsis

```
#include <string.h>
void *memset(void *s, int c, size_t n);
```

## Description

The **memset** () function fills the first *n* bytes of the memory area pointed to by *s* with the constant byte *c* .

## Return Value

The **memset** () function returns a pointer to the memory area *s* .

## Conforming to

SVr4, 4.3BSD, C89, C99, POSIX.1-2001.

## See Also

***[bzero](https://linux.die.net/man/3/bzero)** (3)* , ***[swab](https://linux.die.net/man/3/swab)** (3)* , ***[wmemset](https://linux.die.net/man/3/wmemset)** (3)*

## Referenced By

**[aio](https://linux.die.net/man/7/aio)** (7), **[bstring](https://linux.die.net/man/3/bstring)** (3), **[feature_test_macros](https://linux.die.net/man/7/feature_test_macros)** (7)