---
title: "bcopy(3): copy byte sequence - Linux man page"
source: "https://linux.die.net/man/3/bcopy"
---

# bcopy(3) - Linux man page

## Name

bcopy - copy byte sequence

## Synopsis

```
#include <strings.h>
void bcopy(const void *src, void *dest, size_t n);
```

## Description

The **bcopy** () function copies *n* bytes from *src* to *dest* . The result is correct, even when both areas overlap.

## Return Value

None.

## Conforming to

4.3BSD. This function is deprecated (marked as LEGACY in POSIX.1-2001): use ***[memcpy](https://linux.die.net/man/3/memcpy)** (3)* or ***[memmove](https://linux.die.net/man/3/memmove)** (3)* in new programs. Note that the first two arguments are interchanged for ***[memcpy](https://linux.die.net/man/3/memcpy)** (3)* and ***[memmove](https://linux.die.net/man/3/memmove)** (3)* . POSIX.1-2008 removes the specification of **bcopy** ().

## See Also

***[memccpy](https://linux.die.net/man/3/memccpy)** (3)* , ***[memcpy](https://linux.die.net/man/3/memcpy)** (3)* , ***[memmove](https://linux.die.net/man/3/memmove)** (3)* , ***[strcpy](https://linux.die.net/man/3/strcpy)** (3)* , ***[strncpy](https://linux.die.net/man/3/strncpy)** (3)*

## Referenced By

**[bstring](https://linux.die.net/man/3/bstring)** (3), **[stpcpy](https://linux.die.net/man/3/stpcpy)** (3), **[strcat](https://linux.die.net/man/3/strcat)** (3)