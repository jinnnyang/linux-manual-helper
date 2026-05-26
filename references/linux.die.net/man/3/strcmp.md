---
title: "strcmp(3): compare two strings - Linux man page"
source: "https://linux.die.net/man/3/strcmp"
---

# strcmp(3) - Linux man page

## Name

strcmp, strncmp - compare two strings

## Synopsis

```
#include <string.h>
int strcmp(const char *s1, const char *s2);
int strncmp(const char *s1, const char *s2, size_t n);
```

## Description

The **strcmp** () function compares the two strings *s1* and *s2* . It returns an integer less than, equal to, or greater than zero if *s1* is found, respectively, to be less than, to match, or be greater than *s2* .

The **strncmp** () function is similar, except it only compares the first (at most) *n* bytes of *s1* and *s2* .

## Return Value

The **strcmp** () and **strncmp** () functions return an integer less than, equal to, or greater than zero if *s1* (or the first *n* bytes thereof) is found, respectively, to be less than, to match, or be greater than *s2* .

## Conforming to

SVr4, 4.3BSD, C89, C99.

## See Also

***[bcmp](https://linux.die.net/man/3/bcmp)** (3)* , ***[memcmp](https://linux.die.net/man/3/memcmp)** (3)* , ***[strcasecmp](https://linux.die.net/man/3/strcasecmp)** (3)* , ***[strcoll](https://linux.die.net/man/3/strcoll)** (3)* , ***[string](https://linux.die.net/man/3/string)** (3)* , ***[strncasecmp](https://linux.die.net/man/3/strncasecmp)** (3)* , ***[strverscmp](https://linux.die.net/man/3/strverscmp)** (3)* , ***[wcscmp](https://linux.die.net/man/3/wcscmp)** (3)* , ***[wcsncmp](https://linux.die.net/man/3/wcsncmp)** (3)*

## Referenced By

**[curl_strequal](https://linux.die.net/man/3/curl_strequal)** (3), **[hsearch](https://linux.die.net/man/3/hsearch)** (3), **[librasqal](https://linux.die.net/man/3/librasqal)** (3), **[namealloc](https://linux.die.net/man/3/namealloc)** (3), **[naturalstrcmp](https://linux.die.net/man/3/naturalstrcmp)** (3), **[qsort](https://linux.die.net/man/3/qsort)** (3), **[scandir](https://linux.die.net/man/3/scandir)** (3), **[strxfrm](https://linux.die.net/man/3/strxfrm)** (3)