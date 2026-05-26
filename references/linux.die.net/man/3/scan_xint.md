---
title: scan_xint(3) - Linux man page
source: "https://linux.die.net/man/3/scan_xint"
---

# scan_xint(3) - Linux man page

## Name

scan_xint - parse an unsigned integer in hexadecimal ASCII representation

## Syntax

**#include <scan.h>**

size_t **scan_xint** (const char * *src* ,int * *dest* );

## Description

scan_xint parses an unsigned integer in hexadecimal ASCII representation from *src* and writes the result into *dest* . It returns the number of bytes read from *src* .

## See Also

***[scan_xlong](https://linux.die.net/man/3/scan_xlong)** (3)* , ***scan_xint** (3)* , ***fmt_8int** (3)*

## Referenced By

**[scan_8int](https://linux.die.net/man/3/scan_8int)** (3), **[scan_int](https://linux.die.net/man/3/scan_int)** (3)