---
title: lis_matrix_set_bsc(3) - Linux man page
source: "https://linux.die.net/man/3/lis_matrix_set_bsc"
---

# lis_matrix_set_bsc(3) - Linux man page

## Name

lis_matrix_set_bsc - associate the arrays in the BSC format with the

matrix

## Synopsis

#include "lis.h"

**LIS_INT lis_matrix_set_bsc** ( **LIS_INT bnr** , **LIS_INT bsc** , **LIS_INT bnnz** , **LIS_INT bptr** [], **LIS_INT bindex** [], **LIS_SCALAR value** [], **LIS_MATRIX A** );

## Description

Associate the arrays in the BSC format with matrix A.

## Input

**bnr**
: The row block size

**bnc**
: The column block size

**bnnz**
: 
  The
  
  number of nonzero blocks

**bptr, bindex, value**
: The arrays in the BSC format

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

After **lis_matrix_set_bsc** is called, the function **lis_matrix_assemble** must be called.

## See Also

***[lis](https://linux.die.net/man/3/lis)** (3)*

[http://www.ssisc.org/lis/](http://www.ssisc.org/lis/)