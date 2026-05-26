---
title: imult32(3) - Linux man page
source: "https://linux.die.net/man/3/imult32"
---

# imult32(3) - Linux man page

## Name

imult32 - integer multiplication with overflow checking

## Syntax

**#include <safemult.h>**

int **imult32** (int32 a,int32 b,int32* c);

## Description

imult32 does c=a*b and returns 1.

In case of an integer overflow, imult32 leaves *c* alone and returns 0.

## See Also

***[imult16](https://linux.die.net/man/3/imult16)** (3)* , ***[umult32](https://linux.die.net/man/3/umult32)** (3)* , ***[imult64](https://linux.die.net/man/3/imult64)** (3)*

## Referenced By

**[umult16](https://linux.die.net/man/3/umult16)** (3), **[umult64](https://linux.die.net/man/3/umult64)** (3)