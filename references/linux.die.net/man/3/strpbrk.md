---
title: strpbrk(3) - Linux man page
source: "https://linux.die.net/man/3/strpbrk"
---

# strpbrk(3) - Linux man page

## Name

strpbrk - search a string for any of a set of bytes

## Synopsis

```
#include <string.h>
char *strpbrk(const char *s, const char *accept);
```

## Description

The **strpbrk** () function locates the first occurrence in the string *s* of any of the bytes in the string *accept* .

## Return Value

The **strpbrk** () function returns a pointer to the byte in *s* that matches one of the bytes in *accept* , or NULL if no such byte is found.

## Conforming to

SVr4, 4.3BSD, C89, C99.

## See Also

***[index](https://linux.die.net/man/3/index)** (3)* , ***[memchr](https://linux.die.net/man/3/memchr)** (3)* , ***[rindex](https://linux.die.net/man/3/rindex)** (3)* , ***[strchr](https://linux.die.net/man/3/strchr)** (3)* , ***[string](https://linux.die.net/man/3/string)** (3)* , ***[strsep](https://linux.die.net/man/3/strsep)** (3)* , ***[strspn](https://linux.die.net/man/3/strspn)** (3)* , ***[strstr](https://linux.die.net/man/3/strstr)** (3)* , ***[strtok](https://linux.die.net/man/3/strtok)** (3)* , ***[wcspbrk](https://linux.die.net/man/3/wcspbrk)** (3)*

## Referenced By

**[strrstr](https://linux.die.net/man/3/strrstr)** (3), **[strtok_r](https://linux.die.net/man/3/strtok_r)** (3)