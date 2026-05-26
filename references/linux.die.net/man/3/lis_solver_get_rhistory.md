---
title: lis_solver_get_rhistory(3) - Linux man page
source: "https://linux.die.net/man/3/lis_solver_get_rhistory"
---

# lis_solver_get_rhistory(3) - Linux man page

## Name

lis_solver_get_rhistory - store the residual norm history of the solver

## Synopsis

#include "lis.h"

**LIS_INT lis_solver_get_rhistory** ( **LIS_SOLVER solver** , **LIS_VECTOR v** );

## Description

Store the residual norm history of the solver.

## Input

**solver**
: The solver

## Output

**v**
: The vector

## Exit Status

The following exit values are returned:

0
: The process is normally terminated

unspecified
: 
  An
  
  error occurred

## Note

The vector *v* must be created in advance with the function **lis_vector_create** . When the vector *v* is shorter than the residual history, it stores the residual history in order to the vector *v* .

## See Also

***[lis](https://linux.die.net/man/3/lis)** (3)*

[http://www.ssisc.org/lis/](http://www.ssisc.org/lis/)