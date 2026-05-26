---
title: fmt_longlong(3) - Linux man page
source: "https://linux.die.net/man/3/fmt_longlong"
---

# fmt_longlong(3) - Linux man page

## Name

fmt_longlong - write an ASCII representation of a long long integer

## Syntax

**#include <fmt.h>**

size_t **fmt_longlong** (char * *dest* ,long long *source* );

## Description

fmt_longlong writes an ASCII representation ('-' and '0' to '9', base 10) of *source* to *dest* and returns the number of bytes written.

fmt_longlong does not append \0.

If *dest* equals FMT_LEN (i.e. is zero), fmt_longlong returns the number of bytes it would have written.

For convenience, fmt.h defines the integer FMT_LONG to be big enough to contain every possible fmt_longlong output plus \0.

## See Also

***[scan_longlong](https://linux.die.net/man/3/scan_longlong)** (3)*

## Referenced By

**[buffer_putlonglong](https://linux.die.net/man/3/buffer_putlonglong)** (3)