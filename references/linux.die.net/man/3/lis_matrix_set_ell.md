---
title: lis_matrix_set_ell(3) - Linux man page
source: "https://linux.die.net/man/3/lis_matrix_set_ell"
---

# lis_matrix_set_ell(3) - Linux man page

## Name

lis_matrix_set_ell - associate the arrays in the ELL format with the

matrix

## Synopsis

#include "lis.h"

**LIS_INT lis_matrix_set_ell** ( **LIS_INT maxnzr** , **LIS_INT index** [], **LIS_SCALAR value** [], **LIS_MATRIX A** );

## Description

Associate the arrays in the ELL format with matrix A.

## Input

**maxnzr**
: 
  The maximum number
  
  of nonzero elements in each row

**index, value**
: The arrays in the ELL format

**A**
: The matrix

## Output

**A**
: The matrix associated with the arrays

## Exit Status

The following exit values are returned:

0
: The process is normally terminated

unspecified
: An error occurred

## Note

After **lis_matrix_set_ell** is called, the function **lis_matrix_assemble** must be called.

## See Also

***[lis](https://linux.die.net/man/3/lis)** (3)*

[http://www.ssisc.org/lis/](http://www.ssisc.org/lis/)