---
title: imult16(3) - Linux man page
source: "https://linux.die.net/man/3/imult16"
---

# imult16(3) - Linux man page

## Name

imult16 - integer multiplication with overflow checking

## Syntax

**#include <safemult.h>**

int **imult16** (int16 a,int16 b,int16* c);

## Description

imult16 does c=a*b and returns 1.

In case of an integer overflow, imult16 leaves *c* alone and returns 0.

## See Also

***[umult16](https://linux.die.net/man/3/umult16)** (3)* , ***[imult32](https://linux.die.net/man/3/imult32)** (3)* , ***[imult64](https://linux.die.net/man/3/imult64)** (3)*

## Referenced By

**[umult64](https://linux.die.net/man/3/umult64)** (3)