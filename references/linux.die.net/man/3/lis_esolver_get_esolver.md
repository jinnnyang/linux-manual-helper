---
title: lis_esolver_get_esolver(3) - Linux man page
source: "https://linux.die.net/man/3/lis_esolver_get_esolver"
---

# lis_esolver_get_esolver(3) - Linux man page

## Name

lis_esolver_get_esolver - get the eigensolver number from the eigensolver

## Synopsis

#include "lis.h"

**LIS_INT lis_esolver_get_esolver** ( **LIS_ESOLVER esolver** , **LIS_INT *nsol** );

## Description

Get the eigensolver number from the eigensolver.

## Input

**esolver**
: The eigensolver

## Output

**nsol**
: The eigensolver number

## Exit Status

The following exit values are returned:

0
: The process is normally terminated

unspecified
: An error occurred

## See Also

***[lis](https://linux.die.net/man/3/lis)** (3)*

[http://www.ssisc.org/lis/](http://www.ssisc.org/lis/)