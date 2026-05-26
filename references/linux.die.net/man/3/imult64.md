---
title: imult64(3) - Linux man page
source: "https://linux.die.net/man/3/imult64"
---

# imult64(3) - Linux man page

## Name

imult64 - integer multiplication with overflow checking

## Syntax

**#include <safemult.h>**

int **imult64** (int64 a,int64 b,int64* c);

## Description

imult64 does c=a*b and returns 1.

In case of an integer overflow, imult64 leaves *c* alone and returns 0.

## See Also

***[imult16](https://linux.die.net/man/3/imult16)** (3)* , ***[imult32](https://linux.die.net/man/3/imult32)** (3)* , ***[umult64](https://linux.die.net/man/3/umult64)** (3)*

## Referenced By

**[umult16](https://linux.die.net/man/3/umult16)** (3)