---
title: "wmemchr(3): search wide char in wide-char array - Linux man page"
source: "https://linux.die.net/man/3/wmemchr"
---

# wmemchr(3) - Linux man page

## Name

wmemchr - search a wide character in a wide-character array

## Synopsis

```
#include <wchar.h>
wchar_t *wmemchr(const wchar_t *s, wchar_t c, size_t n);
```

## Description

The **wmemchr** () function is the wide-character equivalent of the ***[memchr](https://linux.die.net/man/3/memchr)** (3)* function. It searches the *n* wide characters starting at *s* for the first occurrence of the wide character *c* .

## Return Value

The **wmemchr** () function returns a pointer to the first occurrence of *c* among the *n* wide characters starting at *s* , or NULL if *c* does not occur among these.

## Conforming to

C99.

## See Also

***[memchr](https://linux.die.net/man/3/memchr)** (3)* , ***[wcschr](https://linux.die.net/man/3/wcschr)** (3)*