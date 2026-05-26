---
title: "wmemcmp(3): compare two arrays of wide-char - Linux man page"
source: "https://linux.die.net/man/3/wmemcmp"
---

# wmemcmp(3) - Linux man page

## Name

wmemcmp - compare two arrays of wide-characters

## Synopsis

```
#include <wchar.h>
int wmemcmp(const wchar_t *s1, const wchar_t *s2, size_t n);
```

## Description

The **wmemcmp** () function is the wide-character equivalent of the ***[memcmp](https://linux.die.net/man/3/memcmp)** (3)* function. It compares the *n* wide-characters starting at *s1* and the *n* wide-characters starting at *s2* .

## Return Value

The **wmemcmp** () function returns zero if the wide-character arrays of size *n* at *s1* and *s2* are equal. It returns an integer greater than zero if at the first differing position *i* ( *i* < *n* ), the corresponding wide-character *s1[i]* is greater than *s2[i]* . It returns an integer less than zero if at the first differing position *i* ( *i* < *n* ), the corresponding wide-character *s1[i]* is less than *s2[i]* .

## Conforming to

C99.

## See Also

***[memcmp](https://linux.die.net/man/3/memcmp)** (3)* , ***[wcscmp](https://linux.die.net/man/3/wcscmp)** (3)*