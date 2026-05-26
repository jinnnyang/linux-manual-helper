---
title: lis_matrix_set_csr(3) - Linux man page
source: "https://linux.die.net/man/3/lis_matrix_set_csr"
---

# lis_matrix_set_csr(3) - Linux man page

## Name

lis_matrix_set_csr - associate the arrays in the CSR format with the

matrix

## Synopsis

#include "lis.h"

**LIS_INT lis_matrix_set_csr** ( **LIS_INT nnz** , **LIS_INT ptr** [], **LIS_INT index** [], **LIS_SCALAR value** [], **LIS_MATRIX A** );

## Description

Associate the arrays in the CSR format with matrix A.

## Input

**nnz**
: The number of nonzero elements

**ptr, index, value**
: The arrays in the CSR format

**A**
: 
  The
  
  matrix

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

After **lis_matrix_set_csr** is called, the function **lis_matrix_assemble** must be called.

## See Also

***[lis](https://linux.die.net/man/3/lis)** (3)*

[http://www.ssisc.org/lis/](http://www.ssisc.org/lis/)