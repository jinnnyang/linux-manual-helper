---
title: case_lowerb(3) - Linux man page
source: "https://linux.die.net/man/3/case_lowerb"
---

# case_lowerb(3) - Linux man page

## Name

case_lowerb - compare strings case-insensitively

## Syntax

**#include <case.h>**

void **case_lowerb** (void* *s* ,size_t *len* );

## Description

case_lowerb converts each 'A' to 'a', 'B' to 'b', ..., 'Z' to 'z' in *s* [0], *s* [1], ..., *s* [ *len* ].

## See Also

***case_lowerb** (3)*

## Referenced By

**[case_lowers](https://linux.die.net/man/3/case_lowers)** (3)