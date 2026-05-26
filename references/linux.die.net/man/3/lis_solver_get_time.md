---
title: lis_solver_get_time(3) - Linux man page
source: "https://linux.die.net/man/3/lis_solver_get_time"
---

# lis_solver_get_time(3) - Linux man page

## Name

lis_solver_get_time - get the execution time from the solver

## Synopsis

#include "lis.h"

**LIS_INT lis_solver_get_time** ( **LIS_SOLVER solver** , **double *times** );

## Description

Get the execution time from the solver.

## Input

**solver**
: 
  The
  
  solver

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