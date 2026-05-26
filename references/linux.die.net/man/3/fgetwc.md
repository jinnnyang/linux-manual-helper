---
title: "fgetwc(3): read wide char from FILE stream - Linux man page"
source: "https://linux.die.net/man/3/fgetwc"
---

# fgetwc(3) - Linux man page

## Name

fgetwc, getwc - read a wide character from a FILE stream

## Synopsis

```
#include <stdio.h>
#include <wchar.h>
wint_t fgetwc(FILE *stream);wint_t getwc(FILE *stream);
```

## Description

The **fgetwc** () function is the wide-character equivalent of the ***[fgetc](https://linux.die.net/man/3/fgetc)** (3)* function. It reads a wide character from *stream* and returns it. If the end of stream is reached, or if *ferror(stream)* becomes true, it returns **WEOF** . If a wide-character conversion error occurs, it sets *errno* to **EILSEQ** and returns **WEOF** .

The **getwc** () function or macro functions identically to **fgetwc** (). It may be implemented as a macro, and may evaluate its argument more than once. There is no reason ever to use it.

For nonlocking counterparts, see ***[unlocked_stdio](https://linux.die.net/man/3/unlocked_stdio)** (3)* .

## Return Value

The **fgetwc** () function returns the next wide-character from the stream, or **WEOF** .

## Errors

Apart from the usual ones, there is

**EILSEQ**
: The data obtained from the input stream does not form a valid character.

## Conforming to

C99, POSIX.1-2001.

## Notes

The behavior of **fgetwc** () depends on the **LC_CTYPE** category of the current locale.

In the absence of additional information passed to the ***[fopen](https://linux.die.net/man/3/fopen)** (3)* call, it is reasonable to expect that **fgetwc** () will actually read a multibyte sequence from the stream and then convert it to a wide character.

## See Also

***[fgetws](https://linux.die.net/man/3/fgetws)** (3)* , ***[fputwc](https://linux.die.net/man/3/fputwc)** (3)* , ***[ungetwc](https://linux.die.net/man/3/ungetwc)** (3)* , ***[unlocked_stdio](https://linux.die.net/man/3/unlocked_stdio)** (3)*

## Referenced By

**[fgets](https://linux.die.net/man/3/fgets)** (3), **[getwchar](https://linux.die.net/man/3/getwchar)** (3)