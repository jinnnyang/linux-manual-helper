---
title: scan_double(3) - Linux man page
source: "https://linux.die.net/man/3/scan_double"
---

# scan_double(3) - Linux man page

## Name

scan_double - parse a floating point number in decimal ASCII representation

## Syntax

**#include <scan.h>**

size_t **scan_double** (const char * *src* ,double * *dest* );

## Description

scan_double parses a floating point number in decimal ASCII representation from *src* and writes the result into *dest* . It returns the number of bytes read from *src* .

## See Also

***[scan_xlong](https://linux.die.net/man/3/scan_xlong)** (3)* , ***[scan_8long](https://linux.die.net/man/3/scan_8long)** (3)* , ***[fmt_ulong](https://linux.die.net/man/3/fmt_ulong)** (3)*

## Referenced By

**[fmt_double](https://linux.die.net/man/3/fmt_double)** (3)