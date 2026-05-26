---
title: "putc(3): output of char/strings - Linux man page"
source: "https://linux.die.net/man/3/putc"
---

# putc(3) - Linux man page

## Name

fputc, fputs, putc, putchar, puts - output of characters and strings

## Synopsis

```
#include <stdio.h>
int fputc(int c, FILE *stream);int fputs(const char *s, FILE *stream);int
putc(int c, FILE *stream);int putchar(int c);int puts(const char *s);
```

## Description

**fputc** () writes the character *c* , cast to an *unsigned char* , to *stream* .

**fputs** () writes the string *s* to *stream* , without its terminating null byte (aq\0aq).

**putc** () is equivalent to **fputc** () except that it may be implemented as a macro which evaluates *stream* more than once.

**putchar(** *c* **);** is equivalent to **putc(** *c* **,** *stdout* **).**

**puts** () writes the string *s* and a trailing newline to *stdout* .

Calls to the functions described here can be mixed with each other and with calls to other output functions from the *stdio* library for the same output stream.

For nonlocking counterparts, see ***[unlocked_stdio](https://linux.die.net/man/3/unlocked_stdio)** (3)* .

## Return Value

**fputc** (), **putc** () and **putchar** () return the character written as an *unsigned* char cast to an *int* or **EOF** on error.

**puts** () and **fputs** () return a nonnegative number on success, or **EOF** on error.

## Conforming to

C89, C99.

## Bugs

It is not advisable to mix calls to output functions from the *stdio* library with low-level calls to ***[write](https://linux.die.net/man/2/write)** (2)* for the file descriptor associated with the same output stream; the results will be undefined and very probably not what you want.

## See Also

***[write](https://linux.die.net/man/2/write)** (2)* , ***[ferror](https://linux.die.net/man/3/ferror)** (3)* , ***[fopen](https://linux.die.net/man/3/fopen)** (3)* , ***[fputwc](https://linux.die.net/man/3/fputwc)** (3)* , ***[fputws](https://linux.die.net/man/3/fputws)** (3)* , ***[fseek](https://linux.die.net/man/3/fseek)** (3)* , ***[fwrite](https://linux.die.net/man/3/fwrite)** (3)* , ***[gets](https://linux.die.net/man/3/gets)** (3)* , ***[putwchar](https://linux.die.net/man/3/putwchar)** (3)* , ***[scanf](https://linux.die.net/man/3/scanf)** (3)* , ***[unlocked_stdio](https://linux.die.net/man/3/unlocked_stdio)** (3)*

## Referenced By

**[explain](https://linux.die.net/man/1/explain)** (1), **[explain](https://linux.die.net/man/3/explain)** (3), **[explain_putc](https://linux.die.net/man/3/explain_putc)** (3), **[explain_putc_or_die](https://linux.die.net/man/3/explain_putc_or_die)** (3), **[fgetln](https://linux.die.net/man/3/fgetln)** (3), **[flockfile](https://linux.die.net/man/3/flockfile)** (3), **[putw](https://linux.die.net/man/3/putw)** (3), **[tgoto](https://linux.die.net/man/3/tgoto)** (3), **[vidputs](https://linux.die.net/man/3/vidputs)** (3), **[wechochar](https://linux.die.net/man/3/wechochar)** (3)