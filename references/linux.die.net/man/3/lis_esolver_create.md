---
title: "lis_esolver_create(3): create eigensolver - Linux man page"
source: "https://linux.die.net/man/3/lis_esolver_create"
---

# lis_esolver_create(3) - Linux man page

## Name

lis_esolver_create - create the eigensolver

## Synopsis

#include "lis.h"

**LIS_INT lis_esolver_create** ( **LIS_ESOLVER *esolver** );

## Description

Create the eigensolver.

## Input

**None**

## Output

**esolver**
: The eigensolver

## Exit Status

The following exit values are returned:

0
: The process is normally terminated

unspecified
: An error occurred

## Note

**esolver** has the information on the eigensolver, the preconditioner, etc.

## See Also

***[lis](https://linux.die.net/man/3/lis)** (3)*

[http://www.ssisc.org/lis/](http://www.ssisc.org/lis/)