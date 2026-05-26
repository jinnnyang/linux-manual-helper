---
title: umult16(3) - Linux man page
source: "https://linux.die.net/man/3/umult16"
---

# umult16(3) - Linux man page

## Name

umult16 - integer multiplication with overflow checking

## Syntax

**#include <safemult.h>**

int **umult16** (uint16 a,uint16 b,uint16* c);

## Description

umult16 does c=a*b and returns 1.

In case of an integer overflow, umult16 leaves *c* alone and returns 0.

## See Also

***[imult16](https://linux.die.net/man/3/imult16)** (3)* , ***[imult32](https://linux.die.net/man/3/imult32)** (3)* , ***[imult64](https://linux.die.net/man/3/imult64)** (3)*

## Referenced By

**[umult32](https://linux.die.net/man/3/umult32)** (3)