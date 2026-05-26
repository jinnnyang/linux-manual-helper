---
title: "fputwc(3): wide char to FILE stream - Linux man page"
source: "https://linux.die.net/man/3/fputwc"
---

# fputwc(3) - Linux man page

## Name

fputwc, putwc - write a wide character to a FILE stream

## Synopsis

```
#include <stdio.h>
#include <wchar.h>
wint_t fputwc(wchar_t wc, FILE *stream);wint_t putwc(wchar_t wc, FILE *stream);
```

## Description

The **fputwc** () function is the wide-character equivalent of the ***[fputc](https://linux.die.net/man/3/fputc)** (3)* function. It writes the wide character *wc* to *stream* . If *ferror(stream)* becomes true, it returns **WEOF** . If a wide-character conversion error occurs, it sets *errno* to **EILSEQ** and returns **WEOF** . Otherwise it returns *wc* .

The **putwc** () function or macro functions identically to **fputwc** (). It may be implemented as a macro, and may evaluate its argument more than once. There is no reason ever to use it.

For nonlocking counterparts, see ***[unlocked_stdio](https://linux.die.net/man/3/unlocked_stdio)** (3)* .

## Return Value

The **fputwc** () function returns *wc* if no error occurred, or **WEOF** to indicate an error.

## Errors

Apart from the usual ones, there is

**EILSEQ**
: Conversion of *wc* to the stream's encoding fails.

## Conforming to

C99, POSIX.1-2001.

## Notes

The behavior of **fputwc** () depends on the **LC_CTYPE** category of the current locale.

In the absence of additional information passed to the ***[fopen](https://linux.die.net/man/3/fopen)** (3)* call, it is reasonable to expect that **fputwc** () will actually write the multibyte sequence corresponding to the wide character *wc* .

## See Also

***[fgetwc](https://linux.die.net/man/3/fgetwc)** (3)* , ***[fputws](https://linux.die.net/man/3/fputws)** (3)* , ***[unlocked_stdio](https://linux.die.net/man/3/unlocked_stdio)** (3)*

## Referenced By

**[fwprintf](https://linux.die.net/man/3/fwprintf)** (3), **[putc](https://linux.die.net/man/3/putc)** (3), **[putwchar](https://linux.die.net/man/3/putwchar)** (3)