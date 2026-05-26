---
title: fmt_long(3) - Linux man page
source: "https://linux.die.net/man/3/fmt_long"
---

# fmt_long(3) - Linux man page

## Name

fmt_long - write an ASCII representation of a long integer

## Syntax

**#include <fmt.h>**

size_t **fmt_long** (char * *dest* ,long *source* );

## Description

fmt_long writes an ASCII representation ('-' and '0' to '9', base 10) of *source* to *dest* and returns the number of bytes written.

fmt_long does not append \0.

If *dest* equals FMT_LEN (i.e. is zero), fmt_long returns the number of bytes it would have written.

For convenience, fmt.h defines the integer FMT_LONG to be big enough to contain every possible fmt_long output plus \0.

## See Also

***[scan_long](https://linux.die.net/man/3/scan_long)** (3)*

## Referenced By

**[buffer_putlong](https://linux.die.net/man/3/buffer_putlong)** (3)