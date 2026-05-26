---
title: "memcpy(3): copy memory area - Linux man page"
source: "https://linux.die.net/man/3/memcpy"
---

# memcpy(3) - Linux man page

## Name

memcpy - copy memory area

## Synopsis

```
#include <string.h>
void *memcpy(void *dest, const void *src, size_t n);
```

## Description

The **memcpy** () function copies *n* bytes from memory area *src* to memory area *dest* . The memory areas must not overlap. Use ***[memmove](https://linux.die.net/man/3/memmove)** (3)* if the memory areas do overlap.

## Return Value

The **memcpy** () function returns a pointer to *dest* .

## Conforming to

SVr4, 4.3BSD, C89, C99, POSIX.1-2001.

## See Also

***[bcopy](https://linux.die.net/man/3/bcopy)** (3)* , ***[memccpy](https://linux.die.net/man/3/memccpy)** (3)* , ***[memmove](https://linux.die.net/man/3/memmove)** (3)* , ***[mempcpy](https://linux.die.net/man/3/mempcpy)** (3)* , ***[strcpy](https://linux.die.net/man/3/strcpy)** (3)* , ***[strncpy](https://linux.die.net/man/3/strncpy)** (3)* , ***[wmemcpy](https://linux.die.net/man/3/wmemcpy)** (3)*

## Referenced By

**[bstring](https://linux.die.net/man/3/bstring)** (3), **[cpu_set](https://linux.die.net/man/3/cpu_set)** (3), **[feature_test_macros](https://linux.die.net/man/7/feature_test_macros)** (7), **[fio](https://linux.die.net/man/1/fio)** (1), **[stpcpy](https://linux.die.net/man/3/stpcpy)** (3), **[strcat](https://linux.die.net/man/3/strcat)** (3)