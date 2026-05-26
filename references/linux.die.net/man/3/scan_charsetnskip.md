---
title: "scan_charsetnskip(3): skip char from set - Linux man page"
source: "https://linux.die.net/man/3/scan_charsetnskip"
---

# scan_charsetnskip(3) - Linux man page

## Name

scan_charsetnskip - skip characters from set

## Syntax

**#include <scan.h>**

size_t **scan_charsetnskip** (const char* *src* , const char* *charset* , size_t *limit* );

## Description

scan_charsetnskip returns the length of the maximum prefix of *src* that consists solely of characters that occur in *charset* (up to and not including the \0). *src* is considered to end at \0 or after *limit* characters.

## See Also

***[scan_noncharsetnskip](https://linux.die.net/man/3/scan_noncharsetnskip)** (3)*