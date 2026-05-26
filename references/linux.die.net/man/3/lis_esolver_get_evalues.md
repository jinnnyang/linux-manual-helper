---
title: lis_esolver_get_evalues(3) - Linux man page
source: "https://linux.die.net/man/3/lis_esolver_get_evalues"
---

# lis_esolver_get_evalues(3) - Linux man page

## Name

lis_esolver_get_evalues - store the eigenvalues in the vector

## Synopsis

#include "lis.h"

**LIS_INT lis_esolver_get_evalues** ( **LIS_ESOLVER esolver** , **LIS_VECTOR v** );

## Description

Store the eigenvalues in vector *v* .

## Input

**esolver**
: The eigensolver

## Output

**v**
: The vector which stores the eigenvalues

## Exit Status

The following exit values are returned:

0
: The process is normally terminated

unspecified
: 
  An
  
  error occurred

## Note

Vector *v* must be created in advance with the function **lis_vector_create** .

## See Also

***[lis](https://linux.die.net/man/3/lis)** (3)*

[http://www.ssisc.org/lis/](http://www.ssisc.org/lis/)