---
title: fmt_ulong(3) - Linux man page
source: "https://linux.die.net/man/3/fmt_ulong"
---

# fmt_ulong(3) - Linux man page

## Name

fmt_ulong - write an ASCII representation of an unsigned long integer

## Syntax

**#include <fmt.h>**

size_t **fmt_ulong** (char * *dest* ,unsigned long *source* );

## Description

fmt_ulong writes an ASCII representation ('0' to '9', base 10) of *source* to *dest* and returns the number of bytes written.

fmt_ulong does not append \0.

If *dest* equals FMT_LEN (i.e. is zero), fmt_ulong returns the number of bytes it would have written.

For convenience, fmt.h defines the integer FMT_ULONG to be big enough to contain every possible fmt_ulong output plus \0.

## See Also

***[scan_ulong](https://linux.die.net/man/3/scan_ulong)** (3)*

## Referenced By

**[buffer_putulong](https://linux.die.net/man/3/buffer_putulong)** (3), **[fmt_ulong0](https://linux.die.net/man/3/fmt_ulong0)** (3), **[scan_double](https://linux.die.net/man/3/scan_double)** (3), **[scan_ushort](https://linux.die.net/man/3/scan_ushort)** (3)