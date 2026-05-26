---
title: fmt_httpdate(3) - Linux man page
source: "https://linux.die.net/man/3/fmt_httpdate"
---

# fmt_httpdate(3) - Linux man page

## Name

fmt_ *httpdate* - write a date in ASCII as in the HTTP protocol

## Syntax

**#include <fmt.h>**

size_t **fmt_httpdate** (char * *dest* ,time_t *source* );

## Description

fmt_ *httpdate* writes a date in ASCII representation as the HTTP protocol defines it: "Sun, 06 Nov 1994 08:49:37 GMT".

fmt_ *httpdate* does not append \0.

If *dest* equals FMT_LEN (i.e. is zero), fmt_ *httpdate* returns the number of bytes it would have written.

The output of fmt_ *httpdate* is 29 until Jan 1st 10000.

## Referenced By

**[scan_httpdate](https://linux.die.net/man/3/scan_httpdate)** (3)