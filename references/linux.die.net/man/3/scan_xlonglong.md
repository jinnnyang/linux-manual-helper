---
title: scan_xlonglong(3) - Linux man page
source: "https://linux.die.net/man/3/scan_xlonglong"
---

# scan_xlonglong(3) - Linux man page

## Name

scan_xlonglong - parse an unsigned long long integer in hexadecimal ASCII representation

## Syntax

**#include <scan.h>**

size_t **scan_xlonglong** (const char * *src* ,unsigned long long* *dest* );

## Description

scan_xlonglong parses an unsigned long long integer in hexadecimal ASCII representation from *src* and writes the result into *dest* . It returns the number of bytes read from *src* .

scan_xlonglong understands both upper and lower case letters.

scan_xlonglong does not expect or understand a "0x" prefix.

## See Also

***[fmt_xlonglong](https://linux.die.net/man/3/fmt_xlonglong)** (3)*