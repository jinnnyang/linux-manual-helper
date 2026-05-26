---
title: scan_ulonglong(3) - Linux man page
source: "https://linux.die.net/man/3/scan_ulonglong"
---

# scan_ulonglong(3) - Linux man page

## Name

scan_ulonglong - parse an unsigned long integer in decimal ASCII representation

## Syntax

**#include <scan.h>**

size_t **scan_ulonglong** (const char * *src* ,unsigned long long * *dest* );

## Description

scan_ulonglong parses an unsigned long long integer in decimal ASCII representation from *src* and writes the result into *dest* . It returns the number of bytes read from *src* .

## See Also

***[scan_longlong](https://linux.die.net/man/3/scan_longlong)** (3)* , ***[fmt_ulonglong](https://linux.die.net/man/3/fmt_ulonglong)** (3)*