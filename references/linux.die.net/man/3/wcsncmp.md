---
title: wcsncmp(3) - Linux man page
source: "https://linux.die.net/man/3/wcsncmp"
---

# wcsncmp(3) - Linux man page

## Name

wcsncmp - compare two fixed-size wide-character strings

## Synopsis

```
#include <wchar.h>
int wcsncmp(const wchar_t *s1, const wchar_t *s2, size_t n);
```

## Description

The **wcsncmp** () function is the wide-character equivalent of the ***[strncmp](https://linux.die.net/man/3/strncmp)** (3)* function. It compares the wide-character string pointed to by *s1* and the wide-character string pointed to by *s2* , but at most *n* wide characters from each string. In each string, the comparison extends only up to the first occurrence of a null wide character (Laq\0aq), if any.

## Return Value

The **wcsncmp** () function returns zero if the wide-character strings at *s1* and *s2* , truncated to at most length *n* , are equal. It returns an integer greater than zero if at the first differing position *i* ( *i* < *n* ), the corresponding wide-character *s1[i]* is greater than *s2[i]* . It returns an integer less than zero if at the first differing position *i* ( *i* < *n* ), the corresponding wide-character *s1[i]* is less than *s2[i]* .

## Conforming to

C99.

## See Also

***[strncmp](https://linux.die.net/man/3/strncmp)** (3)* , ***[wcsncasecmp](https://linux.die.net/man/3/wcsncasecmp)** (3)*

## Referenced By

**[strcmp](https://linux.die.net/man/3/strcmp)** (3)