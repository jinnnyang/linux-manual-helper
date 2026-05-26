---
title: "wmemmove(3): copy array of wide-char - Linux man page"
source: "https://linux.die.net/man/3/wmemmove"
---

# wmemmove(3) - Linux man page

## Name

wmemmove - copy an array of wide-characters

## Synopsis

```
#include <wchar.h>
wchar_t *wmemmove(wchar_t *dest, const wchar_t *src, size_t n);
```

## Description

The **wmemmove** () function is the wide-character equivalent of the ***[memmove](https://linux.die.net/man/3/memmove)** (3)* function. It copies *n* wide characters from the array starting at *src* to the array starting at *dest* . The arrays may overlap.

The programmer must ensure that there is room for at least *n* wide characters at *dest* .

## Return Value

**wmemmove** () returns *dest* .

## Conforming to

C99.

## See Also

***[memmove](https://linux.die.net/man/3/memmove)** (3)* , ***[wmemcpy](https://linux.die.net/man/3/wmemcpy)** (3)*