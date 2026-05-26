---
title: lis_solver_get_timeex(3) - Linux man page
source: "https://linux.die.net/man/3/lis_solver_get_timeex"
---

# lis_solver_get_timeex(3) - Linux man page

## Name

lis_solver_get_timeex - get the detailed information on the execution

time from the solver

## Synopsis

#include "lis.h"

**LIS_INT lis_solver_get_timeex** ( **LIS_SOLVER solver** , **double *times** , **double *itimes** , **double *ptimes** , **double *p_c_times** , **double *p_i_times** );

## Description

Get the detailed information on the execution time from the solver.

## Input

**solver**
: The solver

## Output

**times**
: 
  The total time
  
  in seconds

**itimes**
: The time in seconds of the iterations

**p_c_times**
: 
  The time
  
  in seconds of the creation of the preconditioner

**p_i_times**
: 
  The time in
  
  seconds of the iterations of the preconditioner

## Exit Status

The following exit values are returned:

0
: The process is normally terminated

unspecified
: 
  An
  
  error occurred

## See Also

***[lis](https://linux.die.net/man/3/lis)** (3)*

[http://www.ssisc.org/lis/](http://www.ssisc.org/lis/)