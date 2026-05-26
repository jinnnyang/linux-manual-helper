---
title: "unlocked_stdio(3): nonlocking stdio functions - Linux man page"
source: "https://linux.die.net/man/3/unlocked_stdio"
---

# unlocked_stdio(3) - Linux man page

## Name

getc_unlocked, getchar_unlocked, putc_unlocked, putchar_unlocked - nonlocking stdio functions

## Synopsis

```
#include <stdio.h>

int getc_unlocked(FILE *  stream  );
int getchar_unlocked(void);
int putc_unlocked(int   c  , FILE *  stream  );
int putchar_unlocked(int   c  );

void clearerr_unlocked(FILE *  stream  );
int feof_unlocked(FILE *  stream  );
int ferror_unlocked(FILE *  stream  );
int fileno_unlocked(FILE *  stream  );
int fflush_unlocked(FILE *  stream  );
int fgetc_unlocked(FILE *  stream  );
int fputc_unlocked(int   c  , FILE *  stream  );
size_t fread_unlocked(void *  ptr  , size_t   size  , size_t   n  ,
                      FILE *  stream  );
size_t fwrite_unlocked(const void *  ptr  , size_t   size  , size_t   n  ,
                      FILE *  stream  );

char *fgets_unlocked(char *  s  , int   n  , FILE *  stream  );
int fputs_unlocked(const char *  s  , FILE *  stream  );

#include <wchar.h>

wint_t getwc_unlocked(FILE *  stream  );
wint_t getwchar_unlocked(void);
wint_t fgetwc_unlocked(FILE *  stream  );
wint_t fputwc_unlocked(wchar_t   wc  , FILE *  stream  );
wint_t putwc_unlocked(wchar_t   wc  , FILE *  stream  );
wint_t putwchar_unlocked(wchar_t   wc  );
wchar_t *fgetws_unlocked(wchar_t *  ws  , int   n  , FILE *  stream  );
int fputws_unlocked(const wchar_t *  ws  , FILE *  stream  );
```

Feature Test Macro Requirements for glibc (see **[feature_test_macros](https://linux.die.net/man/7/feature_test_macros)** (7)):

**getc_unlocked** (), **getchar_unlocked** (), **putc_unlocked** (), **putchar_unlocked** ():
: _POSIX_C_SOURCE >= 1 || _XOPEN_SOURCE || _POSIX_SOURCE || _BSD_SOURCE || _SVID_SOURCE

**clearerr_unlocked** (), **feof_unlocked** (), **ferror_unlocked** (), **fileno_unlocked** (), **fflush_unlocked** (), **fgetc_unlocked** (), **fputc_unlocked** (), **fread_unlocked** (), **fwrite_unlocked** ():
: _BSD_SOURCE || _SVID_SOURCE

**fgets_unlocked** (), **fputs_unlocked** (), **getwc_unlocked** (), **getwchar_unlocked** (), **fgetwc_unlocked** (), **fputwc_unlocked** (), **putwchar_unlocked** (), **fgetws_unlocked** (), **fputws_unlocked** ():
: _GNU_SOURCE

## Description

Each of these functions has the same behavior as its counterpart without the "_unlocked" suffix, except that they do not use locking (they do not set locks themselves, and do not test for the presence of locks set by others) and hence are thread-unsafe. See **[flockfile](https://linux.die.net/man/3/flockfile)** (3).

## Conforming To

The four functions **getc_unlocked** (), **getchar_unlocked** (), **putc_unlocked** (), **putchar_unlocked** () are in POSIX.1-2001.

The nonstandard ***_unlocked** () variants occur on a few UNIX systems, and are available in recent glibc. They should probably not be used.

## See Also

**[flockfile](https://linux.die.net/man/3/flockfile)** (3), **[stdio](https://linux.die.net/man/3/stdio)** (3)

## Referenced By

**[ferror](https://linux.die.net/man/3/ferror)** (3), **[fflush](https://linux.die.net/man/3/fflush)** (3), **[fgets](https://linux.die.net/man/3/fgets)** (3), **[fgetwc](https://linux.die.net/man/3/fgetwc)** (3), **[fgetws](https://linux.die.net/man/3/fgetws)** (3), **[fputwc](https://linux.die.net/man/3/fputwc)** (3), **[fputws](https://linux.die.net/man/3/fputws)** (3), **[fread](https://linux.die.net/man/3/fread)** (3), **[getwchar](https://linux.die.net/man/3/getwchar)** (3), **[putc](https://linux.die.net/man/3/putc)** (3), **[putwchar](https://linux.die.net/man/3/putwchar)** (3)