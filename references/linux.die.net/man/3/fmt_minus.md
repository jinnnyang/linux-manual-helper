---
title: "fmt_minus(3): '-' for negative integers - Linux man page"
source: "https://linux.die.net/man/3/fmt_minus"
---

# fmt_minus(3) - Linux man page

## Name

fmt_minus - write '-' for negative integers

## Syntax

**#include <fmt.h>**

size_t **fmt_minus** (char * *dest* ,signed int *source* );

## Description

fmt_minus writes '-' if *source* is negative, nothing otherwise. It returns the number of bytes written.

fmt_minus does not append \0.

If *dest* equals FMT_LEN (i.e. is zero), fmt_minus returns the number of bytes it would have written.

## See Also

***[fmt_plusminus](https://linux.die.net/man/3/fmt_plusminus)** (3)* , ***[scan_plusminus](https://linux.die.net/man/3/scan_plusminus)** (3)*