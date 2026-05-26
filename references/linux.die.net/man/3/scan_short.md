---
title: scan_short(3) - Linux man page
source: "https://linux.die.net/man/3/scan_short"
---

# scan_short(3) - Linux man page

## Name

scan_short - parse an integer in decimal ASCII representation

## Syntax

**#include <scan.h>**

size_t **scan_short** (const char * *src* ,short int * *dest* );

## Description

scan_short parses a short integer in decimal ASCII representation from *src* and writes the result into *dest* . It returns the number of bytes read from *src* .

## See Also

***[scan_int](https://linux.die.net/man/3/scan_int)** (3)* , ***[scan_ushort](https://linux.die.net/man/3/scan_ushort)** (3)* , ***[scan_xshort](https://linux.die.net/man/3/scan_xshort)** (3)* , ***[scan_8short](https://linux.die.net/man/3/scan_8short)** (3)* , ***fmt_short** (3)*