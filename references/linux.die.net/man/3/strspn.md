---
title: "strspn(3): search string for set of bytes - Linux man page"
source: "https://linux.die.net/man/3/strspn"
---

# strspn(3) - Linux man page

## Name

strspn, strcspn - search a string for a set of bytes

## Synopsis

```
#include <string.h>
size_t strspn(const char *s, const char *accept);
size_t strcspn(const char *s, const char *reject);
```

## Description

The **strspn** () function calculates the length (in bytes) of the initial segment of *s* which consists entirely of bytes in *accept* .

The **strcspn** () function calculates the length of the initial segment of *s* which consists entirely of bytes not in *reject* .

## Return Value

The **strspn** () function returns the number of bytes in the initial segment of *s* which consist only of bytes from *accept* .

The **strcspn** () function returns the number of bytes in the initial segment of *s* which are not in the string *reject* .

## Conforming to

SVr4, 4.3BSD, C89, C99.

## See Also

***[index](https://linux.die.net/man/3/index)** (3)* , ***[memchr](https://linux.die.net/man/3/memchr)** (3)* , ***[rindex](https://linux.die.net/man/3/rindex)** (3)* , ***[strchr](https://linux.die.net/man/3/strchr)** (3)* , ***[string](https://linux.die.net/man/3/string)** (3)* , ***[strpbrk](https://linux.die.net/man/3/strpbrk)** (3)* , ***[strsep](https://linux.die.net/man/3/strsep)** (3)* , ***[strstr](https://linux.die.net/man/3/strstr)** (3)* , ***[strtok](https://linux.die.net/man/3/strtok)** (3)* , ***[wcscspn](https://linux.die.net/man/3/wcscspn)** (3)* , ***[wcsspn](https://linux.die.net/man/3/wcsspn)** (3)*

## Referenced By

**[strrstr](https://linux.die.net/man/3/strrstr)** (3), **[strtok_r](https://linux.die.net/man/3/strtok_r)** (3)