---
title: "scan_nonwhitenskip(3): skip non-whitespace - Linux man page"
source: "https://linux.die.net/man/3/scan_nonwhitenskip"
---

# scan_nonwhitenskip(3) - Linux man page

## Name

scan_nonwhitenskip - skip non-whitespace

## Syntax

**#include <scan.h>**

size_t **scan_nonwhitenskip** (const char * *src* ,size_t *limit* );

## Description

scan_nonwhitenskip returns the length of the maximum prefix of *src* that consists solely of non-whitespace characters as defined by **!isspace** .

Normally, this is everything but ' ', '\f', '\n', '\r', '\t', '\v'.

*src* is considered to end at \0 or after *limit* characters.

## See Also

***scan_nonwhitenskip** (3)*

## Referenced By

**[scan_whitenskip](https://linux.die.net/man/3/scan_whitenskip)** (3)