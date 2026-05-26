---
title: scan_8long(3) - Linux man page
source: "https://linux.die.net/man/3/scan_8long"
---

# scan_8long(3) - Linux man page

## Name

scan_8long - parse an unsigned long integer in octal ASCII representation

## Syntax

**#include <scan.h>**

size_t **scan_8long** (const char * *src* ,unsigned long * *dest* );

## Description

scan_8long parses an unsigned long integer in octal ASCII representation from *src* and writes the result into *dest* . It returns the number of bytes read from *src* .

## See Also

***[scan_xlong](https://linux.die.net/man/3/scan_xlong)** (3)*

## Referenced By

**[fmt_8long](https://linux.die.net/man/3/fmt_8long)** (3), **[scan_8int](https://linux.die.net/man/3/scan_8int)** (3), **[scan_double](https://linux.die.net/man/3/scan_double)** (3), **[scan_long](https://linux.die.net/man/3/scan_long)** (3), **[scan_ulong](https://linux.die.net/man/3/scan_ulong)** (3)