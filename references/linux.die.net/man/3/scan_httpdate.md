---
title: "scan_httpdate(3): parse HTTP date - Linux man page"
source: "https://linux.die.net/man/3/scan_httpdate"
---

# scan_httpdate(3) - Linux man page

## Name

scan_ *httpdate* - parse a HTTP date

## Syntax

**#include <scan.h>**

size_t **scan_httpdate** (const char * *src* ,time_t * *dest* );

## Description

scan_ *httpdate* parses a date as defined in the HTTP standard into a time_t. It returns the number of bytes read from *src* (0 for parse error).

The only supported time zone is GMT.

## See Also

***[fmt_httpdate](https://linux.die.net/man/3/fmt_httpdate)** (3)*