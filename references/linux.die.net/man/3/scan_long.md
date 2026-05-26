---
title: scan_long(3) - Linux man page
source: "https://linux.die.net/man/3/scan_long"
---

# scan_long(3) - Linux man page

## Name

scan_long - parse an long integer in decimal ASCII representation

## Syntax

**#include <scan.h>**

size_t **scan_long** (const char * *src* ,long * *dest* );

## Description

scan_long parses a long integer in decimal ASCII representation from *src* and writes the result into *dest* . It returns the number of bytes read from *src* .

## See Also

***[scan_ulong](https://linux.die.net/man/3/scan_ulong)** (3)* , ***[scan_xlong](https://linux.die.net/man/3/scan_xlong)** (3)* , ***[scan_8long](https://linux.die.net/man/3/scan_8long)** (3)* , ***[fmt_long](https://linux.die.net/man/3/fmt_long)** (3)*

## Referenced By

**[scan_int](https://linux.die.net/man/3/scan_int)** (3)