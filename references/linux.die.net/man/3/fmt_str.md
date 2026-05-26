---
title: "fmt_str(3): ASCII string - Linux man page"
source: "https://linux.die.net/man/3/fmt_str"
---

# fmt_str(3) - Linux man page

## Name

fmt_str - write an ASCII string

## Syntax

**#include <fmt.h>**

size_t **fmt_str** (char * *dest* ,const char * *source* );

## Description

fmt_str copies all leading nonzero bytes from *source* to *dest* and returns the number of bytes it copied.

fmt_str does not append \0.

If *dest* equals FMT_LEN (i.e. is zero), fmt_str returns the number of bytes it would have written, i.e. the number of leading nonzero bytes of *source* .

## See Also

***[strcpy](https://linux.die.net/man/3/strcpy)** (3)*