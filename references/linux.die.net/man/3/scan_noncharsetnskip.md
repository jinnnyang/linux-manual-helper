---
title: "scan_noncharsetnskip(3): skip char not from set - Linux man page"
source: "https://linux.die.net/man/3/scan_noncharsetnskip"
---

# scan_noncharsetnskip(3) - Linux man page

## Name

scan_noncharsetnskip - skip characters not from set

## Syntax

**#include <scan.h>**

size_t **scan_noncharsetnskip** (const char* *src* , const char* *charset* , size_t *limit* );

## Description

scan_noncharsetnskip returns the length of the maximum prefix of *src* that consists solely of characters that do not occur in *charset* (up to and not including the \0). *src* is considered to end at \0 or after *limit* characters.

## See Also

***[scan_charsetnskip](https://linux.die.net/man/3/scan_charsetnskip)** (3)*