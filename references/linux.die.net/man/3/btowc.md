---
title: "btowc(3): convert single byte to wide char - Linux man page"
source: "https://linux.die.net/man/3/btowc"
---

# btowc(3) - Linux man page

## Name

btowc - convert single byte to wide character

## Synopsis

```
#include <wchar.h>
wint_t btowc(int c);
```

## Description

The **btowc** () function converts *c* , interpreted as a multibyte sequence of length 1, starting in the initial shift state, to a wide character and returns it. If *c* is **EOF** or not a valid multibyte sequence of length 1, the **btowc** () function returns **WEOF** .

## Return Value

The **btowc** () function returns the wide character converted from the single byte *c* . If *c* is **EOF** or not a valid multibyte sequence of length 1, it returns **WEOF** .

## Conforming to

C99, POSIX.1-2001.

## Notes

The behavior of **btowc** () depends on the **LC_CTYPE** category of the current locale.

This function should never be used. It does not work for encodings which have state, and unnecessarily treats single bytes differently from multibyte sequences. Use either ***[mbtowc](https://linux.die.net/man/3/mbtowc)** (3)* or the thread-safe ***[mbrtowc](https://linux.die.net/man/3/mbrtowc)** (3)* instead.

## See Also

***[mbrtowc](https://linux.die.net/man/3/mbrtowc)** (3)* , ***[mbtowc](https://linux.die.net/man/3/mbtowc)** (3)* , ***[wctob](https://linux.die.net/man/3/wctob)** (3)*

## Referenced By

**[fwprintf](https://linux.die.net/man/3/fwprintf)** (3)