---
title: lis_solver_get_iters(3) - Linux man page
source: "https://linux.die.net/man/3/lis_solver_get_iters"
---

# lis_solver_get_iters(3) - Linux man page

## Name

lis_solver_get_iters - get the number of iterations from the solver

## Synopsis

#include "lis.h"

**LIS_INT lis_solver_get_iters** ( **LIS_SOLVER solver** , **LIS_INT *iters** );

## Description

Get the number of iterations from the solver.

## Input

**solver**
: The solver

## Output

**iters**
: The number of iterations

## Exit Status

The following exit values are returned:

0
: The process is normally terminated

unspecified
: An error occurred

## See Also

***[lis](https://linux.die.net/man/3/lis)** (3)*

[http://www.ssisc.org/lis/](http://www.ssisc.org/lis/)