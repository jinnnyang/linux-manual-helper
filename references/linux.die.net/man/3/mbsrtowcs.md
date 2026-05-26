---
title: mbsrtowcs(3) - Linux man page
source: "https://linux.die.net/man/3/mbsrtowcs"
---

# mbsrtowcs(3) - Linux man page

## Name

mbsrtowcs - convert a multibyte string to a wide-character string

## Synopsis

```
#include <wchar.h>
size_t mbsrtowcs(wchar_t *dest, const char **src,                  size_t
len, mbstate_t *ps);
```

## Description

If *dest* is not a NULL pointer, the **mbsrtowcs** () function converts the multibyte string **src* to a wide-character string starting at *dest* . At most *len* wide characters are written to *dest* . The shift state **ps* is updated. The conversion is effectively performed by repeatedly calling *mbrtowc(dest, *src, n, ps)* where *n* is some positive number, as long as this call succeeds, and then incrementing *dest* by one and **src* by the number of bytes consumed. The conversion can stop for three reasons:

1.
: An invalid multibyte sequence has been encountered. In this case **src* is left pointing to the invalid multibyte sequence, *(size_t) -1* is returned, and *errno* is set to **EILSEQ** .

2.
: *len* non-Laq\0aq wide characters have been stored at *dest* . In this case **src* is left pointing to the next multibyte sequence to be converted, and the number of wide characters written to *dest* is returned.

3.
: The multibyte string has been completely converted, including the terminating null wide character (aq\0aq), which has the side effect of bringing back **ps* to the initial state. In this case **src* is set to NULL, and the number of wide characters written to *dest* , excluding the terminating null wide character, is returned.

If *dest* is NULL, *len* is ignored, and the conversion proceeds as above, except that the converted wide characters are not written out to memory, and that no length limit exists.

In both of the above cases, if *ps* is a NULL pointer, a static anonymous state only known to the **mbsrtowcs** () function is used instead.

The programmer must ensure that there is room for at least *len* wide characters at *dest* .

## Return Value

The **mbsrtowcs** () function returns the number of wide characters that make up the converted part of the wide-character string, not including the terminating null wide character. If an invalid multibyte sequence was encountered, *(size_t) -1* is returned, and *errno* set to **EILSEQ** .

## Conforming to

C99.

## Notes

The behavior of **mbsrtowcs** () depends on the **LC_CTYPE** category of the current locale.

Passing NULL as *ps* is not multithread safe.

## See Also

***[iconv](https://linux.die.net/man/3/iconv)** (3)* , ***[mbsnrtowcs](https://linux.die.net/man/3/mbsnrtowcs)** (3)* , ***[mbstowcs](https://linux.die.net/man/3/mbstowcs)** (3)*

## Referenced By

**[mbrtowc](https://linux.die.net/man/3/mbrtowc)** (3), **[mbsinit](https://linux.die.net/man/3/mbsinit)** (3), **[unicode](https://linux.die.net/man/7/unicode)** (7), **[utf-8](https://linux.die.net/man/7/utf-8)** (7)