---
title: scan_8int(3) - Linux man page
source: "https://linux.die.net/man/3/scan_8int"
---

# scan_8int(3) - Linux man page

## Name

scan_8int - parse an unsigned integer in octal ASCII representation

## Syntax

**#include <scan.h>**

size_t **scan_8int** (const char * *src* ,int * *dest* );

## Description

scan_8int parses an unsigned integer in octal ASCII representation from *src* and writes the result into *dest* . It returns the number of bytes read from *src* .

## See Also

***[scan_8long](https://linux.die.net/man/3/scan_8long)** (3)* , ***[scan_xint](https://linux.die.net/man/3/scan_xint)** (3)* , ***[scan_int](https://linux.die.net/man/3/scan_int)** (3)* , ***fmt_8int** (3)*