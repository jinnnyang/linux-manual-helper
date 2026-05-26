---
title: "towctrans(3): wide-char transliteration - Linux man page"
source: "https://linux.die.net/man/3/towctrans"
---

# towctrans(3) - Linux man page

## Name

towctrans - wide-character transliteration

## Synopsis

```
#include <wctype.h>
wint_t towctrans(wint_t wc, wctrans_t desc);
```

## Description

If *wc* is a wide character, the **towctrans** () function translates it according to the transliteration descriptor *desc* . If *wc* is **WEOF** , **WEOF** is returned.

*desc* must be a transliteration descriptor returned by the ***[wctrans](https://linux.die.net/man/3/wctrans)** (3)* function.

## Return Value

The **towctrans** () function returns the translated wide character, or **WEOF** if *wc* is **WEOF** .

## Conforming to

C99.

## Notes

The behavior of **towctrans** () depends on the **LC_CTYPE** category of the current locale.

## See Also

***[towlower](https://linux.die.net/man/3/towlower)** (3)* , ***[towupper](https://linux.die.net/man/3/towupper)** (3)* , ***[wctrans](https://linux.die.net/man/3/wctrans)** (3)*