---
title: wmemset(3) - Linux man page
source: "https://linux.die.net/man/3/wmemset"
---

# wmemset(3) - Linux man page

## Name

wmemset - fill an array of wide-characters with a constant wide character

## Synopsis

```
#include <wchar.h>
wchar_t *wmemset(wchar_t *wcs, wchar_t wc, size_t n);
```

## Description

The **wmemset** () function is the wide-character equivalent of the ***[memset](https://linux.die.net/man/3/memset)** (3)* function. It fills the array of *n* wide-characters starting at *wcs* with *n* copies of the wide character *wc* .

## Return Value

**wmemset** () returns *wcs* .

## Conforming to

C99.

## See Also

***[memset](https://linux.die.net/man/3/memset)** (3)*