---
title: "putwchar(3): wide char to stdout - Linux man page"
source: "https://linux.die.net/man/3/putwchar"
---

# putwchar(3) - Linux man page

## Name

putwchar - write a wide character to standard output

## Synopsis

```
#include <wchar.h>
wint_t putwchar(wchar_t wc);
```

## Description

The **putwchar** () function is the wide-character equivalent of the ***[putchar](https://linux.die.net/man/3/putchar)** (3)* function. It writes the wide character *wc* to *stdout* . If *ferror(stdout)* becomes true, it returns **WEOF** . If a wide character conversion error occurs, it sets *errno* to **EILSEQ** and returns **WEOF** . Otherwise it returns *wc* .

For a nonlocking counterpart, see ***[unlocked_stdio](https://linux.die.net/man/3/unlocked_stdio)** (3)* .

## Return Value

The **putwchar** () function returns *wc* if no error occurred, or **WEOF** to indicate an error.

## Conforming to

C99.

## Notes

The behavior of **putwchar** () depends on the **LC_CTYPE** category of the current locale.

It is reasonable to expect that **putwchar** () will actually write the multibyte sequence corresponding to the wide character *wc* .

## See Also

***[fputwc](https://linux.die.net/man/3/fputwc)** (3)* , ***[unlocked_stdio](https://linux.die.net/man/3/unlocked_stdio)** (3)*

## Referenced By

**[putc](https://linux.die.net/man/3/putc)** (3)