---
title: lis_esolver_get_time(3) - Linux man page
source: "https://linux.die.net/man/3/lis_esolver_get_time"
---

# lis_esolver_get_time(3) - Linux man page

## Name

lis_esolver_get_time - get the execution time from the eigensolver

## Synopsis

#include "lis.h"

**LIS_INT lis_esolver_get_time** ( **LIS_ESOLVER esolver** , **double *times** );

## Description

Get the execution time from the eigensolver.

## Input

**esolver**
: The eigensolver

## Output

**times**
: The time in seconds of the execution

## Exit Status

The following exit values are returned:

0
: The process is normally terminated

unspecified
: An error occurred

## See Also

***[lis](https://linux.die.net/man/3/lis)** (3)*

[http://www.ssisc.org/lis/](http://www.ssisc.org/lis/)