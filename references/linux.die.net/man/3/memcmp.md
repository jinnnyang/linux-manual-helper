---
title: "memcmp(3): compare memory areas - Linux man page"
source: "https://linux.die.net/man/3/memcmp"
---

# memcmp(3) - Linux man page

## Name

memcmp - compare memory areas

## Synopsis

```
#include <string.h>
int memcmp(const void *s1, const void *s2, size_t n);
```

## Description

The **memcmp** () function compares the first *n* bytes (each interpreted as *unsigned char* ) of the memory areas *s1* and *s2* .

## Return Value

The **memcmp** () function returns an integer less than, equal to, or greater than zero if the first *n* bytes of *s1* is found, respectively, to be less than, to match, or be greater than the first *n* bytes of *s2* .

For a nonzero return value, the sign is determined by the sign of the difference between the first pair of bytes (interpreted as *unsigned char* ) that differ in *s1* and *s2* .

## Conforming to

SVr4, 4.3BSD, C89, C99, POSIX.1-2001.

## See Also

***[bcmp](https://linux.die.net/man/3/bcmp)** (3)* , ***[strcasecmp](https://linux.die.net/man/3/strcasecmp)** (3)* , ***[strcmp](https://linux.die.net/man/3/strcmp)** (3)* , ***[strcoll](https://linux.die.net/man/3/strcoll)** (3)* , ***[strncasecmp](https://linux.die.net/man/3/strncasecmp)** (3)* , ***[strncmp](https://linux.die.net/man/3/strncmp)** (3)* , ***[wmemcmp](https://linux.die.net/man/3/wmemcmp)** (3)*

## Referenced By

**[bstring](https://linux.die.net/man/3/bstring)** (3), **[strxfrm](https://linux.die.net/man/3/strxfrm)** (3)