---
title: "wcscmp(3): compare two wide-char strings - Linux man page"
source: "https://linux.die.net/man/3/wcscmp"
---

# wcscmp(3) - Linux man page

## Name

wcscmp - compare two wide-character strings

## Synopsis

```
#include <wchar.h>
int wcscmp(const wchar_t *s1, const wchar_t *s2);
```

## Description

The **wcscmp** () function is the wide-character equivalent of the ***[strcmp](https://linux.die.net/man/3/strcmp)** (3)* function. It compares the wide-character string pointed to by *s1* and the wide-character string pointed to by *s2* .

## Return Value

The **wcscmp** () function returns zero if the wide-character strings at *s1* and *s2* are equal. It returns an integer greater than zero if at the first differing position *i* , the corresponding wide-character *s1[i]* is greater than *s2[i]* . It returns an integer less than zero if at the first differing position *i* , the corresponding wide-character *s1[i]* is less than *s2[i]* .

## Conforming to

C99.

## See Also

***[strcmp](https://linux.die.net/man/3/strcmp)** (3)* , ***[wcscasecmp](https://linux.die.net/man/3/wcscasecmp)** (3)* , ***[wmemcmp](https://linux.die.net/man/3/wmemcmp)** (3)*