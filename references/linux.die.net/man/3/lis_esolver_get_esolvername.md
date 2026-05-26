---
title: lis_esolver_get_esolvername(3) - Linux man page
source: "https://linux.die.net/man/3/lis_esolver_get_esolvername"
---

# lis_esolver_get_esolvername(3) - Linux man page

## Name

lis_esolver_get_esolvername - get the eigensolver name from the eigensolver

number

## Synopsis

#include "lis.h"

**LIS_INT lis_esolver_get_esolvername** ( **LIS_INT nsol** , har *name);

## Description

Get the eigensolver name from the eigensolver number.

## Input

**nsol**
: The eigensolver number

## Output

**name**
: The eigensolver name

## Exit Status

The following exit values are returned:

0
: The process is normally terminated

unspecified
: An error occurred

## See Also

***[lis](https://linux.die.net/man/3/lis)** (3)*

[http://www.ssisc.org/lis/](http://www.ssisc.org/lis/)