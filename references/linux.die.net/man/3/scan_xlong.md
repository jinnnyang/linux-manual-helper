---
title: scan_xlong(3) - Linux man page
source: "https://linux.die.net/man/3/scan_xlong"
---

# scan_xlong(3) - Linux man page

## Name

scan_xlong - parse an unsigned long integer in hexadecimal ASCII representation

## Syntax

**#include <scan.h>**

size_t **scan_xlong** (const char * *src* ,unsigned long * *dest* );

## Description

scan_xlong parses an unsigned long integer in hexadecimal ASCII representation from *src* and writes the result into *dest* . It returns the number of bytes read from *src* .

scan_xlong understands both upper and lower case letters.

scan_xlong does not expect or understand a "0x" prefix.

## See Also

***[fmt_xlong](https://linux.die.net/man/3/fmt_xlong)** (3)*

## Referenced By

**[scan_8long](https://linux.die.net/man/3/scan_8long)** (3), **[scan_double](https://linux.die.net/man/3/scan_double)** (3), **[scan_long](https://linux.die.net/man/3/scan_long)** (3), **[scan_ulong](https://linux.die.net/man/3/scan_ulong)** (3), **[scan_xint](https://linux.die.net/man/3/scan_xint)** (3)