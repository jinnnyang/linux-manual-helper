---
title: "wmemcpy(3): copy array of wide-char - Linux man page"
source: "https://linux.die.net/man/3/wmemcpy"
---

# wmemcpy(3) - Linux man page

## Name

wmemcpy - copy an array of wide-characters

## Synopsis

```
#include <wchar.h>
wchar_t *wmemcpy(wchar_t *dest, const wchar_t *src, size_t n);
```

## Description

The **wmemcpy** () function is the wide-character equivalent of the ***[memcpy](https://linux.die.net/man/3/memcpy)** (3)* function. It copies *n* wide characters from the array starting at *src* to the array starting at *dest* .

The arrays may not overlap; use ***[wmemmove](https://linux.die.net/man/3/wmemmove)** (3)* to copy between overlapping arrays.

The programmer must ensure that there is room for at least *n* wide characters at *dest* .

## Return Value

**wmemcpy** () returns *dest* .

## Conforming to

C99.

## See Also

***[memcpy](https://linux.die.net/man/3/memcpy)** (3)* , ***[wcscpy](https://linux.die.net/man/3/wcscpy)** (3)* , ***[wmemmove](https://linux.die.net/man/3/wmemmove)** (3)* , ***[wmempcpy](https://linux.die.net/man/3/wmempcpy)** (3)*

## Referenced By

**[mempcpy](https://linux.die.net/man/3/mempcpy)** (3)