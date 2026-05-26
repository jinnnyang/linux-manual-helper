---
title: "scan_whitenskip(3): skip whitespace - Linux man page"
source: "https://linux.die.net/man/3/scan_whitenskip"
---

# scan_whitenskip(3) - Linux man page

## Name

scan_whitenskip - skip whitespace

## Syntax

**#include <scan.h>**

size_t **scan_whitenskip** (const char * *src* ,size_t *limit* );

## Description

scan_whitenskip returns the length of the maximum prefix of *src* that consists solely of whitespace characters as defined by **isspace** .

Normally, this is ' ', '\f', '\n', '\r', '\t', '\v'.

## See Also

***[scan_nonwhitenskip](https://linux.die.net/man/3/scan_nonwhitenskip)** (3)*